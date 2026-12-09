#!/usr/bin/env python3
"""
Deterministic High-DPI Cartographic Physical Relief Map Generator (Day & Dark Mode)

Generates pixel-aligned, multi-resolution WebP basemaps for DistrictChoropleth.tsx:
  1. Wide Regional Surround (Lon [62.0, 92.0], Lat [8.0, 30.0], 3840 x 2976)
     - public/images/maharashtra_relief_day.webp
     - public/images/maharashtra_relief_dark.webp
  2. High-DPI Maharashtra & Western India Core (Lon [70.0, 83.0], Lat [14.0, 23.5], 4096 x 3160, feathered RGBA)
     - public/images/maharashtra_relief_core_day.webp
     - public/images/maharashtra_relief_core_dark.webp

Uses true SRTM + ETOPO1 digital elevation & bathymetry (Terrarium open tiles) combined
with smoothed regional biome aridity/greenness from regional_seamless_satellite_terrain_500m.tif,
guaranteeing:
  - 0.0-pixel misalignment with Maharashtra.Districts.geojson SVG polygons
  - 100% identical terrain & bathymetric features across Light and Dark modes
  - Crisp, non-pixelated shaded relief at all zoom levels
"""

import io
import math
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request
import cv2
import numpy as np
from PIL import Image
import rasterio
from rasterio.enums import Resampling

CACHE_DIR = os.path.join('scratch', 'dem_tile_cache')
WIDE_BOUNDS = (62.0, 92.0, 8.0, 30.0)   # lon_min, lon_max, lat_min, lat_max
CORE_BOUNDS = (70.0, 83.0, 14.0, 23.5)

WIDE_SIZE = (3840, 2976)  # W, H
CORE_SIZE = (4096, 3160)  # W, H


def lonlat_to_tile_xy(lon: float, lat: float, z: int):
    lat_rad = math.radians(max(-85.05, min(85.05, lat)))
    n = 2.0 ** z
    xtile = (lon + 180.0) / 360.0 * n
    ytile = (1.0 - math.log(math.tan(lat_rad) + 1.0 / math.cos(lat_rad)) / math.pi) / 2.0 * n
    return xtile, ytile


def fetch_terrarium_tile(z: int, x: int, y: int) -> np.ndarray:
    import time
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_path = os.path.join(CACHE_DIR, f'z{z}_x{x}_y{y}.png')
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 100:
        im = Image.open(cache_path).convert('RGB')
    else:
        url = f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
        last_err = None
        raw = None
        for attempt in range(4):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=20) as resp:
                    raw = resp.read()
                break
            except Exception as err:
                last_err = err
                time.sleep(0.5 * (attempt + 1))
        if raw is None:
            raise RuntimeError(f'Failed tile {z}/{x}/{y}: {last_err}')
        with open(cache_path, 'wb') as f:
            f.write(raw)
        im = Image.open(io.BytesIO(raw)).convert('RGB')

    arr = np.array(im, dtype=np.float32)
    elev = (arr[:, :, 0] * 256.0 + arr[:, :, 1] + arr[:, :, 2] / 256.0) - 32768.0
    return elev


def build_elevation_grid(bounds, out_size, z: int) -> np.ndarray:
    lon_min, lon_max, lat_min, lat_max = bounds
    out_w, out_h = out_size

    x0_f, y0_f = lonlat_to_tile_xy(lon_min, lat_max, z)
    x1_f, y1_f = lonlat_to_tile_xy(lon_max, lat_min, z)

    tx_min, tx_max = int(math.floor(x0_f)), int(math.floor(x1_f))
    ty_min, ty_max = int(math.floor(y0_f)), int(math.floor(y1_f))

    tiles_w = tx_max - tx_min + 1
    tiles_h = ty_max - ty_min + 1
    mosaic = np.zeros((tiles_h * 256, tiles_w * 256), dtype=np.float32)

    coords = [(tx, ty) for ty in range(ty_min, ty_max + 1) for tx in range(tx_min, tx_max + 1)]
    print(f'Fetching {len(coords)} Terrarium DEM tiles at z={z} ({tiles_w}x{tiles_h})...')

    with ThreadPoolExecutor(max_workers=8) as ex:
        fut_map = {ex.submit(fetch_terrarium_tile, z, tx, ty): (tx, ty) for tx, ty in coords}
        for fut in as_completed(fut_map):
            tx, ty = fut_map[fut]
            tile_elev = fut.result()
            r0 = (ty - ty_min) * 256
            c0 = (tx - tx_min) * 256
            mosaic[r0:r0 + 256, c0:c0 + 256] = tile_elev

    # Reproject from Web Mercator mosaic to exact linear (lon, lat) grid matching SVG projection
    cols = np.linspace(0.0, 1.0, out_w, endpoint=False, dtype=np.float64) + 0.5 / out_w
    rows = np.linspace(0.0, 1.0, out_h, endpoint=False, dtype=np.float64) + 0.5 / out_h
    lon_1d = lon_min + cols * (lon_max - lon_min)
    lat_1d = lat_max - rows * (lat_max - lat_min)

    n = 2.0 ** z
    px_x_1d = ((lon_1d + 180.0) / 360.0 * n - tx_min) * 256.0 - 0.5
    lat_rad_1d = np.radians(lat_1d)
    px_y_1d = ((1.0 - np.log(np.tan(lat_rad_1d) + 1.0 / np.cos(lat_rad_1d)) / np.pi) / 2.0 * n - ty_min) * 256.0 - 0.5

    map_x, map_y = np.meshgrid(px_x_1d.astype(np.float32), px_y_1d.astype(np.float32))
    elev_grid = cv2.remap(
        mosaic,
        map_x,
        map_y,
        interpolation=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE,
    )
    return elev_grid


def build_biome_greenness_grid(bounds, out_size) -> np.ndarray:
    """
    Extracts a silky-smooth macro biome greenness/aridity index in [0, 1] from
    data/regional_seamless_satellite_terrain_500m.tif so lush vs. dry regions have
    natural atlas coloration with ZERO satellite parcel speckle.
    """
    lon_min, lon_max, lat_min, lat_max = bounds
    out_w, out_h = out_size

    with rasterio.open('data/regional_seamless_satellite_terrain_500m.tif') as src:
        # Read at moderate resolution and smooth heavily for clean macro biome transitions
        rw, rh = 1200, 880
        arr = src.read(out_shape=(3, rh, rw), resampling=Resampling.bilinear).astype(np.float32)
        rgb = np.transpose(arr, (1, 2, 0))
        b_left, b_bottom, b_right, b_top = src.bounds

    # Identify water pixels in satellite raster (blue > red) and inpaint them from nearby land
    # so coastal smoothing never bleeds dark ocean colors onto coastal land!
    sat_water = ((rgb[:, :, 2] > rgb[:, :, 0] + 2.0) | (np.max(rgb, axis=2) < 12.0)).astype(np.uint8)

    r = rgb[:, :, 0]
    g = rgb[:, :, 1]
    b = rgb[:, :, 2]
    # Vegetation vs aridity index: higher when green dominates over red/ochre and albedo is darker forest
    luma = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    gr_ratio = (g - r * 0.82) / (g + r + 15.0)
    raw_green = np.clip(0.55 + gr_ratio * 2.2 - (luma - 0.35) * 0.85, 0.0, 1.0).astype(np.float32)

    # Replace water pixels with nearest land value via inpaint before heavy Gaussian blur
    raw_u8 = (raw_green * 255.0).astype(np.uint8)
    inpainted = cv2.inpaint(raw_u8, sat_water, inpaintRadius=7, flags=cv2.INPAINT_TELEA)
    smooth_biome = cv2.GaussianBlur(inpainted.astype(np.float32) / 255.0, (0, 0), sigmaX=14.0, sigmaY=14.0)

    # Remap smooth_biome onto target bounds
    cols = np.linspace(0.0, 1.0, out_w, endpoint=False, dtype=np.float32) + 0.5 / out_w
    rows = np.linspace(0.0, 1.0, out_h, endpoint=False, dtype=np.float32) + 0.5 / out_h
    lon_1d = lon_min + cols * (lon_max - lon_min)
    lat_1d = lat_max - rows * (lat_max - lat_min)

    mx_1d = (lon_1d - b_left) / (b_right - b_left) * rw - 0.5
    my_1d = (b_top - lat_1d) / (b_top - b_bottom) * rh - 0.5
    map_x, map_y = np.meshgrid(mx_1d.astype(np.float32), my_1d.astype(np.float32))

    biome_grid = cv2.remap(
        smooth_biome,
        map_x,
        map_y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE,
    )
    return np.clip(biome_grid, 0.0, 1.0)


def compute_hillshade(elev: np.ndarray, pixel_meters: float, z_exag: float, azimuth_deg: float = 315.0, alt_deg: float = 42.0) -> np.ndarray:
    gy, gx = np.gradient(elev * z_exag, pixel_meters, pixel_meters)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(gy, -gx)

    az = math.radians(azimuth_deg)
    alt = math.radians(alt_deg)

    # Convert compass azimuth (0=N, 90=E) to math angle
    az_math = math.radians(90.0 - azimuth_deg)
    shaded = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az_math - aspect)
    return np.clip(shaded, 0.0, 1.0)


def shade_cartographic_relief(elev: np.ndarray, greenness: np.ndarray, pixel_meters: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Renders BOTH Day Mode and Dark Mode RGB uint8 arrays from the exact same
    elevation, bathymetry, and biome fields -> 100% feature parity & crisp relief.
    Tuned so Peninsular India (0-1500m: Western Ghats, Satpura, Vindhya,
    Eastern Ghats, Deccan spurs & river valleys) has rich, pleasant sculpted relief
    while high Himalayas compress smoothly via tanh without harsh clipping.
    """
    sigma_fine = max(0.70, 380.0 / pixel_meters)
    sigma_mid = max(1.6, 1800.0 / pixel_meters)
    sigma_macro = max(3.5, 5500.0 / pixel_meters)

    elev_fine = cv2.GaussianBlur(elev, (0, 0), sigmaX=sigma_fine, sigmaY=sigma_fine)
    elev_mid = cv2.GaussianBlur(elev, (0, 0), sigmaX=sigma_mid, sigmaY=sigma_mid)
    elev_macro = cv2.GaussianBlur(elev, (0, 0), sigmaX=sigma_macro, sigmaY=sigma_macro)

    # Multi-scale Swiss-style 3D hillshade with smooth tanh roll-off (crisp on Ghats, never harsh on Himalayas)
    hs_fine_nw = compute_hillshade(elev_fine, pixel_meters, z_exag=9.5, azimuth_deg=315.0, alt_deg=42.0)
    hs_mid_nw = compute_hillshade(elev_mid, pixel_meters, z_exag=15.0, azimuth_deg=315.0, alt_deg=40.0)
    hs_macro_nw = compute_hillshade(elev_macro, pixel_meters, z_exag=24.0, azimuth_deg=310.0, alt_deg=38.0)
    hs_fill_w = compute_hillshade(elev_mid, pixel_meters, z_exag=10.0, azimuth_deg=260.0, alt_deg=46.0)

    d_fine = (hs_fine_nw - math.sin(math.radians(42.0))) / 0.30
    d_mid = (hs_mid_nw - math.sin(math.radians(40.0))) / 0.32
    d_macro = (hs_macro_nw - math.sin(math.radians(38.0))) / 0.34
    d_fill = (hs_fill_w - math.sin(math.radians(46.0))) / 0.30

    raw_relief = 0.40 * d_fine + 0.32 * d_mid + 0.18 * d_macro + 0.10 * d_fill
    relief_delta = np.tanh(raw_relief * 1.15)  # smooth [-1, +1] without hard clipping

    # Topographic prominence / ridge vs incised river valley index
    local_prominence = np.tanh((elev_fine - elev_macro) / 140.0)

    # Bathymetric underwater hillshade (continental shelf edge, canyons & Laccadive ridge)
    hs_bathy_fine = compute_hillshade(elev_mid, pixel_meters, z_exag=12.0, azimuth_deg=315.0, alt_deg=44.0)
    hs_bathy_macro = compute_hillshade(elev_macro, pixel_meters, z_exag=22.0, azimuth_deg=315.0, alt_deg=42.0)
    bathy_delta = np.tanh(
        (0.55 * (hs_bathy_fine - math.sin(math.radians(44.0))) + 0.45 * (hs_bathy_macro - math.sin(math.radians(42.0)))) / 0.24
    )

    # Silky anti-aliased coastline transition right around 0m sea level
    land_alpha = np.clip((elev_fine + 1.2) / 2.4, 0.0, 1.0)[:, :, None]

    # Exponential hypsometric curve calibrated for Peninsular India (0-1500m)
    h_pos = np.maximum(0.0, elev_fine)
    hypso = 1.0 - np.exp(-h_pos / 560.0)
    ridge_boost = np.clip(local_prominence * 0.22, -0.12, 0.22)
    hypso_eff = np.clip(hypso + ridge_boost, 0.0, 1.0)
    high_crest = np.clip((h_pos - 720.0) / 1100.0 + np.maximum(0.0, local_prominence) * 0.25, 0.0, 1.0)

    # Ocean bathymetry tiers: shallow coastal shelf (0 to -180m), slope, and deep basin
    depth = np.maximum(0.0, -elev_fine)
    shelf_factor = np.exp(-np.power(depth / 135.0, 1.15))
    mid_sea_factor = np.exp(-depth / 1400.0)
    abyss_factor = np.clip(depth / 3400.0, 0.0, 1.0)

    # Blend elevation hypsometry (primary landform structure) with macro biome aridity
    terrain_tone = np.clip(hypso_eff * 0.72 + (1.0 - greenness) * 0.28, 0.0, 1.0)

    # =========================================================================
    # 1. DARK MODE PALETTE (Matches the sculpted dark slate-teal & bronze-olive atlas style)
    # =========================================================================
    drk_valley_green = np.array([25.0, 44.0, 36.0], dtype=np.float32)   # #192C24 coastal & river lowlands
    drk_plains_olive = np.array([42.0, 52.0, 39.0], dtype=np.float32)   # #2A3427 mid basins
    drk_plateau_warm = np.array([66.0, 59.0, 42.0], dtype=np.float32)   # #423B2A Deccan plateau bronze-olive
    drk_ridge_bronze = np.array([104.0, 86.0, 59.0], dtype=np.float32)  # #68563B Sahyadri / Satpura crests

    s1 = np.clip(terrain_tone / 0.36, 0.0, 1.0)[:, :, None]
    s2 = np.clip((terrain_tone - 0.36) / 0.36, 0.0, 1.0)[:, :, None]
    s3 = np.clip((terrain_tone - 0.68) / 0.32, 0.0, 1.0)[:, :, None]

    drk_land = drk_valley_green * (1.0 - s1) + drk_plains_olive * s1
    drk_land = drk_land * (1.0 - s2) + drk_plateau_warm * s2
    drk_land = drk_land * (1.0 - s3) + drk_ridge_bronze * s3
    drk_land = drk_land * (1.0 - high_crest[:, :, None] * 0.35) + drk_ridge_bronze * (high_crest[:, :, None] * 0.35)

    # Sculpted 3D directional lighting (warm sunlit NW slopes, cool slate-shadow SE slopes)
    drk_sun = np.maximum(0.0, relief_delta)[:, :, None]
    drk_shd = np.maximum(0.0, -relief_delta)[:, :, None]
    drk_land = drk_land * (1.0 + relief_delta[:, :, None] * 0.28) + drk_sun * np.array([16.0, 12.0, 5.0], dtype=np.float32) - drk_shd * np.array([4.0, 3.0, 0.0], dtype=np.float32)

    # Dark Ocean with distinct continental shelf & underwater seamount relief
    drk_sea_abyss = np.array([11.0, 26.0, 36.0], dtype=np.float32)      # #0B1A24 deep basin
    drk_sea_mid = np.array([17.0, 39.0, 51.0], dtype=np.float32)        # #112733 mid ocean
    drk_sea_shelf = np.array([38.0, 74.0, 88.0], dtype=np.float32)      # #264A58 shallow continental shelf
    drk_water = drk_sea_abyss * abyss_factor[:, :, None] + drk_sea_mid * (1.0 - abyss_factor[:, :, None])
    drk_water = drk_water * (1.0 - mid_sea_factor[:, :, None] * 0.25) + drk_sea_mid * (mid_sea_factor[:, :, None] * 0.25)
    drk_water = drk_water * (1.0 - shelf_factor[:, :, None] * 0.85) + drk_sea_shelf * (shelf_factor[:, :, None] * 0.85)
    drk_water = drk_water * (1.0 + bathy_delta[:, :, None] * 0.14)

    drk_rgb = drk_water * (1.0 - land_alpha) + drk_land * land_alpha

    # =========================================================================
    # 2. DAY / LIGHT MODE PALETTE (100% identical terrain features, pleasant atlas colors)
    # =========================================================================
    day_valley_sage = np.array([154.0, 181.0, 145.0], dtype=np.float32) # #9AB591 lush coastal & valley sage
    day_plains_meadow = np.array([184.0, 195.0, 158.0], dtype=np.float32) # #B8C39E soft meadow green-sand
    day_plateau_ochre = np.array([214.0, 195.0, 156.0], dtype=np.float32) # #D6C39C warm Deccan sand-ochre
    day_ridge_terra = np.array([196.0, 156.0, 112.0], dtype=np.float32)   # #C49C70 sculpted terracotta-tan crests

    day_land = day_valley_sage * (1.0 - s1) + day_plains_meadow * s1
    day_land = day_land * (1.0 - s2) + day_plateau_ochre * s2
    day_land = day_land * (1.0 - s3) + day_ridge_terra * s3
    day_land = day_land * (1.0 - high_crest[:, :, None] * 0.35) + day_ridge_terra * (high_crest[:, :, None] * 0.35)

    # Pleasant, balanced daylight 3D relief shading (crisp landforms without harsh dark shadows)
    day_sun = np.maximum(0.0, relief_delta)[:, :, None]
    day_shd = np.maximum(0.0, -relief_delta)[:, :, None]
    day_land = (
        day_land * (1.0 + relief_delta[:, :, None] * 0.19)
        + day_sun * np.array([12.0, 8.0, 2.0], dtype=np.float32)
        - day_shd * np.array([10.0, 7.0, 1.0], dtype=np.float32)
    )

    # Daylight Ocean with crisp turquoise-teal continental shelf & subtle underwater ridge texture
    day_sea_abyss = np.array([98.0, 142.0, 164.0], dtype=np.float32)    # #628EA4 deep ocean teal-blue
    day_sea_mid = np.array([116.0, 159.0, 179.0], dtype=np.float32)     # #749FB3 mid ocean
    day_sea_shelf = np.array([168.0, 206.0, 216.0], dtype=np.float32)   # #A8CED8 shallow turquoise shelf
    day_water = day_sea_abyss * abyss_factor[:, :, None] + day_sea_mid * (1.0 - abyss_factor[:, :, None])
    day_water = day_water * (1.0 - mid_sea_factor[:, :, None] * 0.25) + day_sea_mid * (mid_sea_factor[:, :, None] * 0.25)
    day_water = day_water * (1.0 - shelf_factor[:, :, None] * 0.85) + day_sea_shelf * (shelf_factor[:, :, None] * 0.85)
    day_water = day_water * (1.0 + bathy_delta[:, :, None] * 0.11)

    # Subtle shoreline stroke for clean coastal legibility in both modes
    coast_edge = 4.0 * land_alpha * (1.0 - land_alpha)
    day_rgb = day_water * (1.0 - land_alpha) + day_land * land_alpha
    day_rgb = day_rgb * (1.0 - coast_edge * 0.22) + np.array([78.0, 118.0, 136.0], dtype=np.float32) * (coast_edge * 0.22)
    drk_rgb = drk_rgb * (1.0 - coast_edge * 0.22) + np.array([48.0, 90.0, 106.0], dtype=np.float32) * (coast_edge * 0.22)

    return (
        np.clip(day_rgb, 0, 255).astype(np.uint8),
        np.clip(drk_rgb, 0, 255).astype(np.uint8),
    )


def make_feathered_alpha(w: int, h: int, pad: int = 96) -> np.ndarray:
    ax = np.ones(w, dtype=np.float32)
    ay = np.ones(h, dtype=np.float32)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, pad, dtype=np.float32))
    ax[:pad] = ramp
    ax[-pad:] = ramp[::-1]
    ay[:pad] = ramp
    ay[-pad:] = ramp[::-1]
    alpha = np.minimum(ax[None, :], ay[:, None])
    return (alpha * 255.0).astype(np.uint8)


def main():
    os.makedirs('public/images', exist_ok=True)

    # 1. Wide Regional Layer (z=7 DEM, ~868m spacing across 30x22 deg)
    print('=== Building Wide Regional Relief Maps (3840 x 2976) ===')
    elev_wide = build_elevation_grid(WIDE_BOUNDS, WIDE_SIZE, z=7)
    green_wide = build_biome_greenness_grid(WIDE_BOUNDS, WIDE_SIZE)
    px_m_wide = (30.0 * 111320.0 * math.cos(math.radians(19.0))) / WIDE_SIZE[0]
    day_wide, drk_wide = shade_cartographic_relief(elev_wide, green_wide, pixel_meters=px_m_wide)

    Image.fromarray(day_wide).save('public/images/maharashtra_relief_day.webp', 'WEBP', quality=90, method=6)
    Image.fromarray(drk_wide).save('public/images/maharashtra_relief_dark.webp', 'WEBP', quality=90, method=6)

    # 2. High-DPI Maharashtra & Western India Core Layer (z=9 DEM, ~350m spacing, 4096 x 3160)
    print('=== Building High-DPI Core Relief Maps (4096 x 3160) ===')
    elev_core = build_elevation_grid(CORE_BOUNDS, CORE_SIZE, z=9)
    green_core = build_biome_greenness_grid(CORE_BOUNDS, CORE_SIZE)
    px_m_core = (13.0 * 111320.0 * math.cos(math.radians(19.0))) / CORE_SIZE[0]
    day_core, drk_core = shade_cartographic_relief(elev_core, green_core, pixel_meters=px_m_core)

    alpha = make_feathered_alpha(CORE_SIZE[0], CORE_SIZE[1], pad=96)
    day_core_rgba = np.dstack([day_core, alpha])
    drk_core_rgba = np.dstack([drk_core, alpha])

    Image.fromarray(day_core_rgba, 'RGBA').save('public/images/maharashtra_relief_core_day.webp', 'WEBP', quality=92, method=6)
    Image.fromarray(drk_core_rgba, 'RGBA').save('public/images/maharashtra_relief_core_dark.webp', 'WEBP', quality=92, method=6)

    for fn in [
        'maharashtra_relief_day.webp',
        'maharashtra_relief_dark.webp',
        'maharashtra_relief_core_day.webp',
        'maharashtra_relief_core_dark.webp',
    ]:
        sz = os.path.getsize(os.path.join('public/images', fn)) / (1024 * 1024)
        print(f'  Saved {fn}: {sz:.2f} MB')


if __name__ == '__main__':
    main()

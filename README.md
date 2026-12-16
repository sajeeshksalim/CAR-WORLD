# CAR WORLD

Personal Android car catalogue by Sajeesh Khan — global car brands and models with
specifications, known problems, and approximate prices in Saudi Riyal (SAR), plus an
EMI / lease calculator and search filters. Glass-style UI with selectable wallpapers.

## Install
Download the latest APK: **Releases → CAR-WORLD.apk**
(`https://github.com/sajeeshksalim/car-world/releases/latest/download/CAR-WORLD.apk`)

## Updating car data (no reinstall needed)
1. Edit the data files in `tools/` (prices are in thousands of SAR).
2. Bump `VERSION` in `tools/build_data.py`.
3. Run `python3 tools/build_data.py` → writes `data/cars.json`.
4. Push. The app downloads the new file (Settings → Update car data now, or automatically once a day).

## Build
GitHub Actions builds a release APK on every push to `main` (data-only changes don't rebuild).
Optional signing secrets: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`.
Without them the APK is signed with a temporary debug key.

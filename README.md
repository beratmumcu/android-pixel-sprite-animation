# Android Pixel Sprite Animation

A minimal Kotlin sample that plays a pixel-art loop using Android's AnimationDrawable. The original demo robot is drawn on a 32 × 32 grid. Its source GIF is exported at 256 × 256, then converted offline into 32 × 32 PNG frames and an Android animation list.

## Build and run

Open the project in Android Studio with JDK 17, Android SDK Platform 36.1 and Build Tools 36.1.0. Run the app on Android 7.0 (API 24) or later. From the command line, run ./gradlew assembleDebug (gradlew.bat assembleDebug on Windows).

The PNGs and animation list are checked in, so building the Android app requires no Python setup. The Activity starts the animation when visible and stops it on exit. Bitmap filtering is disabled to keep the pixel edges sharp.

## Regenerate the resources

Install Pillow with python -m pip install Pillow, then run python tools/compile_loops.py. The converter reads GIFs from sprites/. Each frame must round-trip through 32 × 32 with nearest-neighbor scaling and preserve the exact original RGBA pixels. Each frame keeps its original delay. Use Android resource names such as robot_idle.gif for input files.

## Performance context

In a separate PixelBuddy benchmark on a Samsung SM-S721B, the same hedgehog walking scenario used 25.2% of one CPU core with the original 256 × 256 GIF and 19.4% with prepared frames. PSS was 66.0 MiB and 63.2 MiB, respectively. These were short device-specific measurements in the PixelBuddy benchmark harness. This robot demo illustrates the technique.

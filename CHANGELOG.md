# Changelog

All notable releases of Gloso for macOS are documented in this file.

## [1.1.9] - 2026-12-30

### New

- Combined Categories and Collections into manual and smart collections with automatic hiding when empty and lossless conversion between types.

### Improved

- Added `Cmd+0` 100% zoom toggle and sharper previews, captures, and card edges.
- Refined labels across all 16 languages and compact icons in Settings.

### Fixed

- Fixed Clipboard History search focus and minor UI issues.

## [1.1.8] - 2026-12-28

### Improved

- Zero background activity when Clipboard History is off, with automatic exclusion for Apple Passwords.
- Faster multi-page PDF privacy scanning and clearer redaction notices.

### Fixed

- Minor UI and settings fixes.

## [1.1.7] - 2026-12-27

![Gloso 1.1.7 — Smaller Native Builds & Workspace Polish](/visuals/changelog-1.1.7.webp)

### Improved

- **Smaller Native Builds**: Dedicated Apple Silicon and Intel downloads with a smaller app and installer size.
- **Workspace & Library**: Clearer separation between Categories and Collections in the sidebar, cleaner list view columns, and refined File menu actions.
- **System Monitor & Localization**: Clearer memory pressure indicators in the Menu Bar and refined wording across all 16 languages.

### Fixed

- Minor fixes to Library list view, clipboard alignment, and settings.

## [1.1.6] - 2026-12-26

### Improved

- Lower background energy usage and smoother capture, compression, and previews.

### Fixed

- Minor fixes to clipboard search, capture, and previews.

## [1.1.5] - 2026-12-24

![Gloso 1.1.5 — Capture Presets, Clipboard Filters & Automation Rules](/visuals/changelog-1.1.5.webp)

### New

- **Capture Presets**: Run post-process presets during capture with a grouped editor and live pipeline previews.
- **Clipboard Filters**: Filter by source app, search with fuzzy and pinyin matching, and send items straight to OCR, Card Studio, or compression.
- **Automation Rules**: Set minimum file size thresholds, filename conflict handling, and grouped batch notifications.

### Improved

- **Sharing & Cloud**: Faster sharing, batch upload progress with cancel and retry, and smoother similar-asset lookup.
- **Performance & Reliability**: Smoother navigation in large libraries, cleaner preview toolbars, faster file cleanup, and safer network folder fallbacks.

## [1.1.4] - 2026-12-21

### Improved

- Faster image imports, instant Inspector color palettes, and smoother responsiveness across large libraries, previews, and clipboard history.

### Fixed

- Improved stability when reading damaged or multi-frame images and restoring library data.

## [1.1.3] - 2026-12-21

![Gloso 1.1.3 — Folder Automation, Resizable History & Clean Window Capture](/visuals/changelog-1.1.3.webp)

### New

- **Folder Automation**: Convert files to your chosen format during in-place compression and automatically update matching file references in the folder.
- **Subfolder Depth**: Set a maximum scan depth when Subfolders is enabled, with rule options tailored to the selected file types.
- **History Popovers**: Drag the edges or corners to resize Folder Automation and Cloud Sync Run History popovers without expanding the task list.

### Improved

- **Window Capture**: Cleaner captures of popovers, sheets, and translucent windows—no clipped edges, dimmed appearance, or background windows showing through.
- **Features Window**: Redesigned with compact previews, clearer descriptions, colored icons, and a single Activate button.
- **Translation & OCR**: Shorter error messages and quicker action buttons (`Retry`, `Edit Source`, `Language Packs`).

### Fixed

- Fixed a background crash when stopping Folder Automation tasks and improved overall reliability.

## [1.1.2] - 2026-12-20

### Improved

- **Smooth Zoom Across Previews & Studio**: Smooth, cursor-anchored double-click and trackpad smart-zoom animations across Preview, Design, Share Card, Collage, and Markup, with `Option` + double-click zoom-out and reduced-motion support.
- **Instant Preview Opening**: Eliminated first-frame flicker when opening local, comparison, design, and pinned previews.
- **Pro Activation**: Automatically enables core Pro features upon first license activation while respecting your existing preferences.
- **Performance, OCR & Stability**: Improved mixed-script OCR accuracy, network efficiency, licensing reliability, and overall stability.

### Fixed

- Fixed Collage double-click zoom interfering with slot asset replacement and inline text editing; zoom now triggers cleanly on empty backdrop double-clicks, `Option` + double-click, and trackpad smart-zoom.

## [1.1.1] - 2026-12-19

![Gloso 1.1.1 — Ignore Rules, Creative Presets & Sync Polish](/visuals/changelog-1.1.1.webp)

### New

- **Ignore Rules & Preset Templates**: Configure glob-based ignore patterns with smart defaults and one-click preset templates across Folder Automation, Cloud Local Folder Sync, and Cloud Sync Tasks, plus a minimum-savings guard for in-place compression.
- **Creative Studio Presets**: Added editorial collage templates (including the 4-slot editorial arch), quick collage style presets, and Share Card presets with compact micro-previews.
- **Interactive Menu Bar Drop Overlay**: Drag files directly onto the Menu Bar drop overlay with reliable drag-state cleanup.

### Improved

- **Visual Fidelity & Compact UI**: Pure exterior collage shadows without edge fringe, sharper ultra-large image previews, compact micro-previews across Settings, Collage, and Share Card, and streamlined icon-only template controls.
- **Automation & Sync Performance**: Accelerated directory scanning, ignore-rule matching, and cloud sync activity indexing for large folder trees.

### Fixed

- Fixed collage render priority-inversion hangs, slot clipping and drag-ghosting artifacts, and macOS 12 compatibility in Folder Automation rule editing.

## [1.1.0] - 2026-12-19

![Gloso 1.1.0 — Waterfall, Automation & Smarter Search](/visuals/changelog-1.1.0.webp)

### New

- **Editorial Waterfall Layout**: Browse your local Library and Cloud Storage in a virtualized, varied-width waterfall layout with keyboard navigation.
- **Task-Based Folder Automation**: Manage watched-folder rules from a toolbar popover with parallel in-place compression, file filtering, auto-OCR, tagging, collection assignment, cloud auto-upload, and run history.
- **OCR-Indexed Library Search**: Search recognized text from images and documents directly in the Library.
- **Preview Reader**: Browse PDFs, design files, and multi-frame images with collapsible overview sidebars, in-PDF search, outline, rotation, and keyboard scrolling.

### Improved

- **Privacy Redaction & Markup**: Upgraded local PII detection with angled 4-corner masks, multi-page PDF privacy scanning and flattened metadata-stripped export, rotatable annotations, and a streamlined Privacy Scan bar.
- **In-Place Compression**: When "Keep original after compression" is off, compressed images now atomically replace the original file under its original filename.
- **Floating Inspectors & Workspace Polish**: Preview, Cloud, and Creative Studio share floating Liquid Glass inspectors without canvas reflow, paired with unified glass toolbar menus, an adaptive status bar, sidebar color filtering, and cleaner drag-and-drop feedback.
- **Clipboard, Text History & Menu Bar**: Added type-to-search auto-focus in Clipboard History, redesigned Settings → Text History with hover actions and double-click restore, and added an Off mode for Menu Bar drag-and-drop.
- **Thumbnails, Previews & Responsiveness**: Sharper previews for large and extreme-aspect-ratio assets, faster disk caching, and improved startup and cloud sync reliability.

### Fixed

- Resolved edge cases in waterfall scrolling, preview keyboard dismissal, outbound drag-and-drop file types, and missing referenced file indicators.

## [1.0.2] - 2026-12-17

### Improved

- **Updates**: Improved the app update mechanism and reliability.

## [1.0.1] - 2026-12-17

### New

- **Manage Permissions Window**: Standalone permissions guide aligned beside System Settings with drag-and-drop assistance.

### Improved

- **Storage Cleanup**: Consolidated library cleanup actions into a single Trash-recoverable menu under Settings → General → Storage.
- **CLI Integration Settings**: Simplified install, update, and status controls under Settings → General.
- **Syntax Highlighting**: Updated `lumis` to the latest version.

### Fixed

- Fixed a crash when opening the Manage Permissions window.

## [1.0.0] - 2026-12-16

![Gloso 1.0.0 — The Complete Native macOS Visual Toolkit](/visuals/changelog-1.0.0.webp)

### New

- **Screen Capture & Markup**: Area, window, and scrolling capture with non-destructive blur, mosaic, highlights, arrows, step numbers, text, and crop, plus local Privacy Scan to redact sensitive details.
- **Image & Video Optimization**: Local AVIF, WebP, PNG, JPEG, GIF, and HEIC compression and conversion with batch queues, watched folders, custom presets, metadata stripping, video compression, and Video-to-GIF.
- **Offline OCR, Translation & Speech**: On-screen text extraction and offline translation for selected or typed text, with CJK pronunciation guides and adjustable speech playback.
- **Library & Floating Previews**: Organize images, videos, audio, PDFs, fonts, design files, and code snippets with built-in Categories, tags, collections, ratings, notes, color filtering, duplicate detection, and always-on-top pinned previews.
- **Card Studio & Collage**: Create Retina PNG share cards and multi-cell collages from screenshots, code snippets, or text with customizable templates and backgrounds.
- **Cloud Storage & Extensions**: Connect Cloudflare R2, AWS S3, Alibaba Cloud OSS, Tencent Cloud COS, Backblaze B2, WebDAV, or SMB shares for browsing, previews, uploads, link sharing, and folder sync, alongside sandboxed JavaScript extensions.
- **Native macOS Experience**: Built for macOS 12.0+ (Apple Silicon & Intel) in 16 languages with Launch at Login, in-app Changelog, automatic Sparkle updates, and a one-time perpetual Gloso Pro license.

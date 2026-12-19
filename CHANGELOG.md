# Changelog

All notable releases of Gloso for macOS are documented in this file.

## [1.1.0] - 2026-12-19

### Added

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

### Added

- **Manage Permissions Window**: Standalone permissions guide aligned beside System Settings with drag-and-drop assistance.

### Improved

- **Storage Cleanup**: Consolidated library cleanup actions into a single Trash-recoverable menu under Settings → General → Storage.
- **CLI Integration Settings**: Simplified install, update, and status controls under Settings → General.
- **Syntax Highlighting**: Updated `lumis` to the latest version.

### Fixed

- Fixed a crash when opening the Manage Permissions window.

## [1.0.0] - 2026-12-16

### Added

- **Screen Capture & Markup**: Area, window, and scrolling capture with non-destructive blur, mosaic, highlights, arrows, step numbers, text, and crop, plus local Privacy Scan to redact sensitive details.
- **Image & Video Optimization**: Local AVIF, WebP, PNG, JPEG, GIF, and HEIC compression and conversion with batch queues, watched folders, custom presets, metadata stripping, video compression, and Video-to-GIF.
- **Offline OCR, Translation & Speech**: On-screen text extraction and offline translation for selected or typed text, with CJK pronunciation guides and adjustable speech playback.
- **Library & Floating Previews**: Organize images, videos, audio, PDFs, fonts, design files, and code snippets with built-in Categories, tags, collections, ratings, notes, color filtering, duplicate detection, and always-on-top pinned previews.
- **Card Studio & Collage**: Create Retina PNG share cards and multi-cell collages from screenshots, code snippets, or text with customizable templates and backgrounds.
- **Cloud Storage & Extensions**: Connect Cloudflare R2, AWS S3, Alibaba Cloud OSS, Tencent Cloud COS, Backblaze B2, WebDAV, or SMB shares for browsing, previews, uploads, link sharing, and folder sync, alongside sandboxed JavaScript extensions.
- **Native macOS Experience**: Built for macOS 12.0+ (Apple Silicon & Intel) in 16 languages with Launch at Login, in-app Changelog, automatic Sparkle updates, and a one-time perpetual Gloso Pro license.

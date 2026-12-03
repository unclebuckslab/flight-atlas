# Flight atlas

A personal travel map: everywhere flown or driven, what's booked, and where to go next, on one interactive globe.

This repository holds the app's code. Trip data is not here; it lives in the app's database.

## What's in the app

- **Map:** MapLibre GL JS globe that flattens to a flat map as you zoom in, with coastlines, borders, lakes, rivers, major roads, cities and shaded relief.
- **Trips:** flights, drives, train and ferry legs, drawn as great-circle arcs or along real road geometry. Visited countries and US states are shaded.
- **Places been:** collections of point places (ski mountains, summits, national parks) with their own markers.
- **Filtering:** Been / Going / Dreaming tabs, filter pills (what, when, where, how), saved views, a year timeline, per-trip tick boxes.
- **Focus and detail:** click a trip, year, airport, route, state, country or collection to fade everything else; hover cards with visit counts.
- **Replay:** draws the travel history in date order.
- **Ask the atlas:** a plain-language question is answered from the trip data and applied to the map as filters and highlights.
- **Suggestions tray:** trips proposed by outside agents (email and calendar) wait for Add or Dismiss.

## Layout

| Path | What it is |
|---|---|
| `app/index.html` | The whole app: markup, styles and script in one file |
| `app/airports.json` | Airport codes, coordinates and city names |
| `app/countries-50m.json`, `app/states-10m.json` | Shapes used for "which country or state is this point in" |
| `app/countries-10m.json` | Finer country shapes used for drawing |
| `app/lakes.json`, `rivers.json`, `roads.json`, `admin1.json`, `cities.json` | Map detail, loaded after the trips are on screen |
| `app/glyphs.json` | Label fonts (Noto Sans regular, bold, italic) as base64 glyph ranges |
| `app/relief-world.webp`, `app/relief-na.webp` | Shaded relief overlays |
| `tools/` | Scripts that built the map detail files from Natural Earth data |

## How it runs today

The app is published as a private Claude artifact. The artifact provides hosting, a per-user document database (`db`), sign-in (`user`) and calls to Claude from the page (`sample`). With none of those present the app falls back to local storage in the browser.

Libraries load from public CDNs: D3 7.8.5, topojson 3.0.2, MapLibre GL JS 5.24.1.

## Data model

- `trips/{id}`: name, start, end, datesLabel, note, plan, tags, travelers, source, group, color
- `flights/{id}`: one document per leg. trip, seq, mode (fly, drive, train, boat), from, to (airport codes, or empty when the stop is a pin), fromPt / toPt ({name, lat, lon}), date, airline, flightNo, miles, route, status
- `places/{id}`: want-to-go places
- `spots/{id}`: places been. name, short, lat, lon, kind (ski, peak, park), group, note, date
- `suggest/{id}`: proposed trips. kind, source, title, start, end, note, legs, dismissed, added
- `settings/style`, `settings/views`: colors and saved views

A leg's `route` is real road geometry stored as `d4:` followed by space-separated longitude/latitude deltas at 1e-4 degrees, with the first pair absolute.

## Credits

- Map data: [Natural Earth](https://www.naturalearthdata.com/) (public domain), via [world-atlas](https://github.com/topojson/world-atlas) and [us-atlas](https://github.com/topojson/us-atlas)
- Fonts: Noto Sans (SIL Open Font License), glyph files from [maplibre/demotiles](https://github.com/maplibre/demotiles)
- Map engine: [MapLibre GL JS](https://maplibre.org/)

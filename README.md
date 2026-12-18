# LMU Livery Templates

Studio 397's livery templates for Le Mans Ultimate, for LMU Paint Booth to download on computers without the game. The game installs the same files in `Le Mans Ultimate\Support\LiveryTemplates`.

The templates are on the [latest release](../../releases/latest): one gzipped PSD per car, a 320 px picture of each, and `templates.json`, the list the app reads.

## templates.json

| Field | |
|---|---|
| `name` | File name without extension |
| `file` | File name of the PSD |
| `url` | The download, relative to the list |
| `size` | Bytes of the PSD |
| `download` | Bytes of the download |
| `sha256` | SHA-256 of the PSD |
| `thumb` | The picture, relative to the list |

## A new set of templates

```
python3 pack.py <folder with the .psd files> <output folder> --thumbs <folder with a <name>.png per template>
```

Publish a new release with every file in the output folder. The app reads `releases/latest/download/templates.json`, so it uses the newest release, which has to hold all the templates, not only the changed ones.

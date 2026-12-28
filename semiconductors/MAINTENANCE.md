# Maintaining the field guide

[README.md](README.md) is the manuscript. Edit the text, cite the original source at the point of use and retain the source’s date, conditions and publication status. Use a new dated report for a material correction or product status change. Keep published PDF editions at their original addresses.

## Build the reader

From the repository root, run `python3 semiconductors/render.py` with markdown-it-py 3 installed. Check in the resulting standalone [index.html](index.html) alongside its inputs. The calendar build copies the ready-to-read edition and PDF into its output. It requires only the standard library.

Each level-two heading begins a print page. Keep its stable fragment and short navigation title in `CHAPTERS` in [render.py](render.py). If a page moves, check the chapter groups, the job table links and the selectors used by [template.html](template.html). Test formula searches with both plain and subscript digits, internal links after filtering, and the wavelength, power and timing controls on desktop and mobile.

## Prepare a new PDF edition

Set the edition date and PDF filename in the manuscript, template, renderer, calendar build and calendar entry. Keep the previous editions in the build list. Print the generated page from Google Chrome using A4, the stylesheet margins, background graphics and no browser headers or footers. Open the file from the folder containing the guide. To print a working copy from WSL, use a temporary directory on the Windows drive. The command below leaves the default browser alone.

```bash
work=$(mktemp -d '/mnt/c/Users/rharr/AppData/Local/Temp/aiworks-semi-XXXXXXXX')
cp semiconductors/index.html "$work/"
'/mnt/c/Program Files/Google/Chrome/Application/chrome.exe' \
  --headless=new --no-first-run --no-default-browser-check \
  --user-data-dir="$(wslpath -w "$work/profile")" --no-pdf-header-footer \
  --print-to-pdf="$(wslpath -w "$work/print.pdf")" \
  "file:///$(wslpath -m "$work")/index.html"
python3 semiconductors/render.py --bookmark "$work/print.pdf" "$work/bookmarked.pdf"
```

The bookmark step requires PyMuPDF. It verifies chapter starts and checks for local file links. Review the output before copying it to its new dated filename. Inspect a few links and check all pages for clipping. Delete the temporary working directory after review.

Run the calendar checks in [the calendar instructions](../calendar/README.md) and build with `python3 tools/build_calendar.py`. The public site and the owner’s private copy use the same static files.

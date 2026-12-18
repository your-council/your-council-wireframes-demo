# Your Council — Demo site

A worked demo council site for the **Your Council** front-end framework.
This is Stage 1: black, white and grey wireframes that show structure, hierarchy and component behaviour.

The demo covers one full journey:

**Home → Transport and Streets → Roads and highways → Report a pothole**

It uses plain HTML, CSS and vanilla JavaScript. There is no build step and no dependencies.

## View it locally

Open `index.html` in a browser, or serve the folder with a local web server:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Homepage |
| `transport-and-streets.html` | Service area homepage |
| `roads-and-highways.html` | Topic homepage |
| `report-a-pothole.html` | Content page |
| `404.html` | Page not found |

## Shared files

`css/styles.css` and `js/components.js` also exist in the `your-council-wireframes-docs` repo.
Keep the two copies byte-identical: change a component in both repos in the same commit.

The full design record is in `DESIGN.md` in the `your-council-design` repo.

## Deploy

Spacefast starts builds by hand for now. Auto build is off.
To publish a change:

1. Commit and push to `main`.
2. Open the Spacefast Builds page and click **Build Now**.

Live site: <https://your-council-wireframes-demo.space.fast/>

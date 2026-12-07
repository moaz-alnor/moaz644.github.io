# Moaz Alnor — Mechanical Design & Robotics

An employer-focused portfolio featuring mechanical CAD, robotics, engineering simulation, research, and experience. Published at **https://moazalnor.me**.

## Website files

The deployed website lives in `site/`:

- `index.html`: homepage, selected projects, capabilities, experience, research, and contact.
- `fixed-wing-uav.html`, `robotic-arm.html`, `quadcopter.html`, `warehouse.html`: project detail pages.
- `styles.css` and `app.js`: responsive styling, project filters, mobile navigation, image enlargement, and email copying.
- `assets/`: original project images, local fonts, portrait, and CV request links.
- `CNAME`, `robots.txt`, and `sitemap.xml`: domain and search metadata.

The site is static and has no Node dependency or compilation step. Edit these files directly. The previous Next.js source in `app/`, `public/`, and the root package/configuration files is retained as a reference; it is no longer the publishing source.

## Local preview

```sh
python3 -m http.server 8000 --directory site
```

Open `http://localhost:8000`. Validate before committing:

```sh
python3 scripts/validate_site.py
```

## Deployment

`.github/workflows/deploy.yml` validates pull requests. Pushes to `main` validate and publish `site/` through the existing GitHub Pages deployment. Manual deployment is available on `main` through **Actions → Deploy Portfolio to GitHub Pages → Run workflow**.

Keep **Settings → Pages → Source** set to **GitHub Actions** and the existing custom domain set to `moazalnor.me`. This change does not require DNS changes. Pull request builds do not deploy.

To restore the former website after merging, revert the redesign merge commit and let the existing workflow redeploy the previous source.

## Content

The four selected projects are the fixed-wing UAV, articulated robotic arm, truss-frame quadcopter, and warehouse robotics simulation. CAD work and simulation work are labeled separately. The warehouse visual is a concept illustration, and that project is marked in progress. Project descriptions and assets come from the previous portfolio; experience and credentials come from the supplied mechanical design CV.

CV buttons open an email request. The private CV PDF is not included in this public repository.

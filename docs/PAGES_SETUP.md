# Website preview and launch

The website is a static project with no external dependencies. Preview it locally from the repository root:

```bash
python -m http.server 8000 --directory docs
```

Open http://localhost:8000.

Run `python scripts/build_site_data.py` when the registry changes. The site omits pending-review records and repository URL fields from its interactive graph.

## Launch (not enabled yet)

Review the entire repository and website content for branding, ownership, publication permission, and licensing. GitHub Pages may expose site content publicly even when its source repository is private. Do not enable Pages before approval.

When approved, use repository Settings → Pages → Deploy from a branch, select `main` and the `/docs` folder, and save. The expected project URL is `https://shmouses.github.io/Eureka-AI-Labs/` after successful deployment. See [GitHub's official publishing guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

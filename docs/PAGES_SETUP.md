# Website preview and launch

The website is a static project with no external dependencies. Preview it locally from the repository root:

```bash
python -m http.server 8000 --directory docs
```

Open http://localhost:8000.

Run `python scripts/build_site_data.py` when the registry changes. The site omits pending-review records and repository URL fields from its interactive graph.

## Public deployment

The research website is published at [shmouses.github.io/Eureka-AI-Labs](https://shmouses.github.io/Eureka-AI-Labs/).

GitHub Pages is configured to deploy from the `main` branch, using the `/docs` folder. The initial Pages deployment and registry validation completed successfully. HTTPS is enabled.

For future updates, review all proposed public changes for branding, ownership, publication permission, licensing and confidential material. Run the checks in [AGENTS.md](../AGENTS.md) before merging changes. Verify the deployment in GitHub Actions and open the live website after changes to the site.

See [GitHub's official publishing guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

# OpenWorks

Open source ideas, designs and guides for off-grid communications.

The site is built with [Jekyll](https://jekyllrb.com/) and the [Just the Docs](https://just-the-docs.com/) theme, and published with GitHub Pages.

## Structure

```
_config.yml              Site settings (title, colours, navigation, search, footer)
index.md                 Home page
docs/
  getting-started.md
  ideas/                 One page per project idea (index.md is the section page)
  hardware/
  software/
  guides/
  faq.md
  contributing.md
_templates/idea-template.md   Copy this to start a new idea page (not published)
assets/images/           Logo, favicon and images
_sass/custom/custom.scss Custom CSS overrides
.github/workflows/pages.yml   Builds and deploys the site
```

## Publishing

1. Merge into `main`.
2. In **Settings → Pages**, set **Source** to **GitHub Actions**.
3. The site is published at <https://tthhaaddddeeuuss.github.io/openworks/>.

## Previewing locally

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000/openworks/>.

---
title: Contributing
nav_order: 10
---

# Contributing

Ideas, build logs, corrections and photos are all welcome.

## Ways to help

- **Suggest an idea**: open an issue on [GitHub](https://github.com/tthhaaddddeeuuss/openworks/issues) describing it.
- **Improve a page**: use the *Edit this page on GitHub* link at the bottom of any page.
- **Add a build**: copy `_templates/build-template.md` into `docs/builds/`, fill it in and open a pull request.

## Writing pages

Pages are written in Markdown. Each page starts with front matter that controls where it appears in the navigation:

```yaml
---
title: My Page
parent: Hardware   # optional: the section it belongs to
nav_order: 2       # optional: position within the section
---
```

See the [Just the Docs documentation](https://just-the-docs.com/) for more formatting options.

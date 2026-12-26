**English | [Русский](PHONE_CHECK.ru.md)**

[← Hyperbolic Field Agricultural Study](../README.md) · [Guide index](README.md)

<div align="center">

# Checking on a phone: what to open and what to look at

</div>

The automated checks (`tests/test_mobile.py`) make sure that every figure on these pages has a portrait phone twin, that the pages offer it, and that its text is large enough. They do not replace a real phone or the GitHub app. This page is a short list for a person with a phone in hand; it takes about 10 minutes.

## Where to look

Check both ways, because they show pages differently:

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. The root [`README.md`](../README.md): the banner and five figures.
2. [The plan](DESIGN.md): three figures in a row.
3. [Evidence](EVIDENCE.md): the claimed-versus-shown figure and the former wide table, now a list.
4. [IP, team and ecosystem](ECOSYSTEM.md): two figures, the team list and narrower tables.
5. [Figure gallery](FIGURES.md): former wide tables, now lists with long file paths.
6. Any of them in Russian, for comparison.

## What to look at

- **Figures.** The portrait variant opens, not a shrunken desktop one. Small text reads without zooming. Nothing is cut off at the edges.
- **Tables.** None runs off the right edge of the screen.
- **Folded blocks.** The "Figure description" line under a figure opens on a tap and holds the text of the figure.
- **Links.** "Back" links at the top and the links inside the lists lead where they should.
- **Themes.** On the light theme the dark figures look tidy; on the dark theme they do not merge with the page.

## Known in advance

- The folder trees (front page and [Navigation and structure](NAVIGATION.md)) are code blocks; on a phone they scroll sideways inside their own box.
- The small navigation icons have no phone variant; they are shown as they are.
- The dated study pages under `studies/` are research records and were not adapted.
- Text on the portrait figures is 13 to 34 units on a 400-unit-wide drawing, so about 12.7 px and more on a 390 px screen.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme. That is enough to reproduce it.

# Diagrams

Drawn in the look of the platform's other repositories and exported as PNG
at 2x.

## System overview

`docs/images/system-overview{,-dark}.png`: the invite checker with its
neighbours. The picture of the whole platform is in
[platform-gitops](https://github.com/famedly/platform-gitops). To
regenerate, with Google Chrome:

```sh
python3 docs/diagrams/gen.py <dir>
for name in system-overview system-overview-dark; do
  google-chrome --headless --hide-scrollbars --virtual-time-budget=10000 --window-size=748,500 --force-device-scale-factor=2 \
    --screenshot=docs/images/$name.png "file://$(realpath <dir>)/$name.html"
done
```

On macOS, `google-chrome` is
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`.

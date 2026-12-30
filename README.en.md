# SOMEDAY · Winter letters

![SOMEDAY](showcase/cover.svg)

[简体中文](README.md) · [Architecture & roadmap · 中文](DEVELOPMENT.md) · [Checks](https://github.com/wenjun-uni/someday-winter-post/actions/workflows/checks.yml) · **[Try it online](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/someday-winter-post/)** · [Releases](https://github.com/wenjun-uni/someday-winter-post/releases)

Write about something you wish you could find again. Your words and optional voice recording shape a snowflake. A reply adds another layer to the pattern.

![SOMEDAY · Sample session](showcase/preview.png)

[**One Thing I Miss · Growth experiment**](operations/README.md) · [Live case](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/cases/someday/)

## Make a letter

Open `index.html` in a modern browser or serve the project locally with Python 3.

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

1. Open the [local page](http://127.0.0.1:8080/) and select **填入示例** to load a fictional letter.
2. Rotate the snowflake and change its color. If your browser supports recording, you can add up to 15 seconds of audio after granting permission.
3. Seal the letter, choose **拆开信封** and add a reply on the same device.
4. Save a PNG wallpaper or download a standalone HTML letter.

## What leaves the page

Drafts live in memory and disappear when you close the page. Anyone with the exported HTML can read the letter and reply and play the embedded recording. The wallpaper includes the text describing what you want to find. Inspect exports before sharing. The app has no online delivery, accounts or payments. A text-only letter works without microphone access.

## Related projects

[LOOP 08](https://github.com/wenjun-uni/loop08-sampler) · [LivePair](https://github.com/wenjun-uni/livepair) · [All projects](https://github.com/wenjun-uni/wenjun-uni)

## License

[MIT](LICENSE) applies to the original code contributed here. Upstream code, third-party data, assets and trademarks retain their own terms.

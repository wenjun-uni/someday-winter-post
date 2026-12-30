# SOMEDAY · 圣诞失物招领处

![SOMEDAY](showcase/cover.svg)

[English](README.en.md) · [架构、开发与路线图](DEVELOPMENT.md) · [自动测试](https://github.com/wenjun-uni/someday-winter-post/actions/workflows/checks.yml) · **[在线演示](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/demo/someday-winter-post/)** · [发布版本](https://github.com/wenjun-uni/someday-winter-post/releases)

把一件想找回的小事写成冬日来信，文字和声音会决定雪花的纹路。可以拖动旋转雪花，换一种颜色，或在拆信后补一句回信，给原来的雪花再添一层冰枝。

![SOMEDAY · 示例画面](showcase/preview.png)

这个本地版保留了原项目的雪花算法、录音与壁纸生成功能。网页使用设备字体和程序绘图，打开时没有预置照片、录音或背景音乐。

[**One Thing I Miss · 增长实验设计**](operations/README.md) · [互动案例](https://wenjun-uni-projects.wenjunzeng.chatgpt.site/cases/someday/)

## 安装与体验

下载并解压仓库，直接打开 `index.html`。也可在仓库根目录使用 Python 3 启动本地静态服务。

```sh
python3 -m http.server 8080 --bind 127.0.0.1
```

在浏览器里访问 [本机页面](http://127.0.0.1:8080/)。结束时在终端按 Ctrl+C。

1. 选择「填入示例」查看虚构来信，也可以填写收信人、失物、正文和落款。
2. 可选录制一段不超过 15 秒的语音。浏览器不支持录音或不允许麦克风时，仍可写纯文字信件。
3. 封好信件，选择「拆开信封」。同一台设备上的读者可以填写回信。
4. 点击「保存雪花壁纸」下载 PNG，或选择「保存静态信件」下载带有雪花图案的独立 HTML 文件。

## 隐私与保存

录音只在点击按钮并授权后开始。信件保留在页面内存，关闭页面后草稿丢失。下载的静态信件可离线打开，任何持有文件的人都能阅读正文、回信并播放附带的录音。壁纸上会出现「想找回什么」这一栏的文字。

项目不含在线收件服务、支付、订单或后台配置。无需登录，也不会代为发送信件。请自行保管保存的文件，不要提交私人信件。

## 代码与验证

- `snow.js` 实现六重对称结晶、回信叠加、飘雪和手机壁纸绘制。
- `record.js` 处理浏览器录音、音量检测及限时停止。
- `app.js` 处理写信、预览、旋转和静态文件导出。

已在离线 Chrome 中验证示例、封信、拆封和下载。未使用真实麦克风测试录音，浏览器的录音格式和播放支持可能不同。

## 相关项目

[LOOP 08](https://github.com/wenjun-uni/loop08-sampler) · [LivePair](https://github.com/wenjun-uni/livepair) · [作品目录](https://github.com/wenjun-uni/wenjun-uni)

## 许可范围

本项目的原创代码采用 [MIT 许可](LICENSE)。上游代码、第三方数据、素材和商标分别遵循原有条款。

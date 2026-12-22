[![Wild Reverse · 野生逆向｜图解软件逆向入门指南](assets/readme-banner.webp)](https://wildaxiang.github.io/wild-reverse/)

[**在线阅读**](https://wildaxiang.github.io/wild-reverse/) · [只看图解](https://wildaxiang.github.io/wild-reverse/gallery.html) · [工具速查](https://wildaxiang.github.io/wild-reverse/07.html) · [交流与反馈](https://github.com/wildaxiang/wild-reverse/issues)

**正向开发：** 需求 → 设计 → 源代码 → 构建 → 软件

**逆向工程（Reverse Engineering）：** 软件 → 观察行为 → 分析结构 → 理解实现原理

AI 可以帮你读代码、解释一个功能是怎么实现的。难的是判断：**哪些只是 AI 的推测，哪些已经运行验证过？**

这份指南写给有开发经验、第一次接触软件逆向的人。我们从你熟悉的开发过程出发，用手绘图解和日常案例讲清软件由什么组成、怎么运行，以及如何验证 AI 的分析。

## 先看两张图

| 我写的代码是怎么运行起来的？ | 拿到软件后，能还原出什么？ |
|---|---|
| [![从 HTML、Java、C++ 和 Python 的日常操作看编译、链接与运行](assets/readme-run.webp)](assets/02-run-files.png) | [![从源代码、字节码和机器码看直接阅读、反汇编与反编译的区别](assets/readme-read.webp)](assets/02-read-files.png) |

点图放大，选一个你熟悉的文件。左图看它是怎么生成或运行的，右图看拿到它后能读出什么。[阅读第 02 篇：编译与反编译](https://wildaxiang.github.io/wild-reverse/02.html)

## 从哪里开始？

下面的目录可以直接在 GitHub 阅读。用手机看图或想随手查术语，推荐[网页版](https://wildaxiang.github.io/wild-reverse/)：点图放大，点带虚线的词看解释。

| 主题 | 要弄清的问题 |
|---|---|
| [01 软件的组成](01-软件的组成.md) | 下载的安装包、装好的应用和源码工程有什么区别？ |
| [02 编译与反编译](02-编译与反编译.md) | 代码是怎么运行的？反编译能找回原始源码吗？ |
| [03 不同类型的软件](03-不同类型的软件.md) | 同样是桌面软件或手机 App，里面的代码为什么不一样？ |
| [04 软件运行原理](04-软件运行原理.md) | 为什么关掉播放器窗口，音乐还在播放？ |
| [05 逆向工程的核心技术](05-逆向工程的核心技术.md) | AI 找到了相关代码，能证明它实际执行了吗？ |
| [06 软件修改与重新构建](06-软件修改与重新构建.md) | 给番茄钟加个「+5 分钟」按钮，没有源码也能改吗？一定要重新编译吗？ |
| [07 常用逆向工具](07-常用逆向工具.md) | 看请求、查文件、读代码，分别用什么工具？ |

## 第一次和 AI 一起分析软件

假如 AI 说「找到了自动保存的代码」，先问一句：

> 你只是读到了这段代码，还是实际改过一条笔记，确认新内容自动写进了文件？

想动手试试，可以从 [REA 官方笔记示例](https://rea.tools/zh-CN/first-investigation/)开始。先和 AI 一起预测一条笔记导出成 CSV 后的样子，再对照实际输出。

只研究自有或获授权的材料。查看、修改和再发布是不同的权限。遇到没讲清楚的概念，欢迎在 [Issues](https://github.com/wildaxiang/wild-reverse/issues) 里说说你卡在哪一步。请用虚构数据举例，不要上传私人文件或完整日志。

---

[野生阿象](https://github.com/wildaxiang) · *Stay wild. Stay curious.*

文档采用 CC BY 4.0，原创代码片段采用 MIT，详见 [LICENSE](LICENSE)。

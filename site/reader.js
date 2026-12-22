const terms = {
  可执行文件:
    "操作系统可以加载运行的文件。安装程序和安装后的应用都可能是 .exe。",
  动态库: "程序启动或运行时才加载的代码库，例如 Windows 上的 .dll。",
  Clang: "编译 C、C++ 等语言的工具，也可以调用内置汇编器生成机器码。",
  objdump: "查看编译产物的命令行工具，例如把机器码显示成汇编指令。",
  Ghidra: "程序分析工具，既能看汇编指令，也能查看推测出的伪代码。",
  JDK: "Java 开发工具包。既有编译器 javac，也有运行 Java 程序所需的组件。",
  JVM: "Java 虚拟机，负责处理 Main.class 里的字节码。它可以解释执行，也可以在运行时编译部分代码。",
  字节码:
    "给虚拟机等运行环境处理的指令。比如 javac 把 Main.java 编译成的 Main.class 里就有字节码。",
  目标文件:
    "构建过程的中间文件，如 main.obj。已有机器码，但可能还要关联其他文件中的函数。",
  链接器:
    "把一个文件里的函数调用和另一个文件里的实现对应起来，生成可执行文件或库的工具。",
  机器码: "CPU 能直接执行的指令编码。例如 x86 的返回指令可写成十六进制 C3。",
  反汇编: "把编码后的指令翻译成符号，例如把 x86 的 C3 读成 ret（返回）。",
  反编译: "根据编译后的指令推测接近源码的逻辑，不一定找得回变量名和注释。",
  伪代码: "用接近源码的形式说明程序在做什么，不一定能直接运行。",
  原生代码:
    "为特定处理器生成的机器指令。一个应用里也可以同时有脚本和原生代码。",
  进程: "正在运行的程序实例。关掉播放器窗口时，播放进程可能还在工作。",
  线程: "进程里执行任务的一条路径。一个线程可以响应点击，另一个负责播放声音。",
  调用栈:
    "当前还没返回的一串函数调用。沿着它往回看，就能知道是谁调用了当前函数。",
  静态分析: "不运行目标程序，阅读代码和文件，判断它可能怎样工作。",
  动态分析: "运行获授权的程序，观察这一次的实际行为。",
  交叉引用: "引用某段代码或数据的位置。两处引用并不代表运行了两次。",
  代码签名: "用于验证签署身份和签署后内容是否改变，不代表程序一定安全。",
  抓包: "记录网络中传输的数据包。看到流量不代表能读到加密的正文。",
  调试器: "可以暂停程序、查看变量和调用栈的工具。",
};
function annotate(root) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const nodes = [],
    seen = new Set();
  while (walker.nextNode()) {
    if (
      !walker.currentNode.parentElement.closest("a,code,h2,button,figcaption")
    )
      nodes.push(walker.currentNode);
  }
  const pattern = new RegExp(Object.keys(terms).join("|"), "g");
  for (const node of nodes) {
    const text = node.data,
      fragment = document.createDocumentFragment();
    let at = 0;
    for (const match of text.matchAll(pattern)) {
      const word = match[0];
      if (seen.has(word)) continue;
      seen.add(word);
      const b = document.createElement("button");
      b.className = "term";
      b.textContent = word;
      b.setAttribute("aria-label", "解释：" + word);
      b.onclick = () => {
        const dialog = document.querySelector("#term");
        dialog.querySelector("h2").textContent = word;
        dialog.querySelector("p").textContent = terms[word];
        dialog.showModal();
      };
      fragment.append(text.slice(at, match.index), b);
      at = match.index + word.length;
    }
    if (at) {
      fragment.append(text.slice(at));
      node.replaceWith(fragment);
    }
  }
  if (seen.size) {
    const note = document.createElement("span");
    note.className = "hint";
    note.textContent = " · 点虚线词看解释";
    document.querySelector(".eyebrow").append(note);
  }
}

function startReader(images) {
  const $ = (s) => document.querySelector(s);
  if ($("#prose")) annotate($("#prose"));
  const viewer = $("#viewer"),
    canvas = $(".canvas"),
    image = $(".canvas img");
  let index = 0;
  function zoom(on) {
    canvas.classList.toggle("big", on);
    $("#zoom").textContent = on ? "适应屏幕" : "放大";
    canvas.scrollTo(0, 0);
  }
  function show(i) {
    if (!images[i]) return;
    index = i;
    const [n, src, alt] = images[i];
    image.src = src;
    image.alt = alt;
    $("#source").href = n + ".html";
    $("#save").href = src;
    $("#count").textContent = `${i + 1} / ${images.length}`;
    $("#prev").disabled = !i;
    $("#next").disabled = i === images.length - 1;
    if (!viewer.open) viewer.showModal();
    zoom(false);
  }
  document.querySelectorAll("[data-image]").forEach((a) => {
    a.onclick = (e) => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      show(Number(a.dataset.image));
    };
  });
  document.querySelectorAll("dialog").forEach((d) => {
    d.querySelector(".close").onclick = () => d.close();
    d.onclick = (e) => {
      if (e.target === d) d.close();
    };
  });
  $("#prev").onclick = () => show(index - 1);
  $("#next").onclick = () => show(index + 1);
  image.onclick = $("#zoom").onclick = () =>
    zoom(!canvas.classList.contains("big"));
  viewer.onkeydown = (e) => {
    if (e.target === canvas && canvas.classList.contains("big")) return;
    if (e.key === "ArrowRight") show(index + 1);
    if (e.key === "ArrowLeft") show(index - 1);
  };
  if ($(".gallery")) {
    const i = images.findIndex(
      ([, src]) => "#" + src.split("/")[1].split(".")[0] === location.hash,
    );
    if (i >= 0) show(i);
    viewer.onclose = () => {
      if (location.hash) location.replace("#main");
    };
  }
}

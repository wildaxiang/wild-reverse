# 03 HTTP请求与响应

HTTP 是客户端与服务端交换消息的协议。HTTPS 在传输时保护这些消息。下面是测试商城查询运费的简化示例：

```text
POST /shipping HTTP/1.1
Content-Type: application/json

{"amount": 49}
```

第一行说明要做什么。请求头（Header）说明内容是 JSON 格式，空行后的请求体（Body）给出金额 49 元。

```text
HTTP/1.1 200 OK
Content-Type: application/json

{"fee": 6}
```

`200` 表示这次查询成功，`fee` 才是运费。查询成功和免运费是两回事。

[下一篇：序列化与数据格式](04-序列化与数据格式.md) · [返回知识地图](../../README.md#知识地图)

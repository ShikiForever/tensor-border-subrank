# 三阶张量的边界子秩与维数界

**简体中文** · [English](README.en.md)

**TR-30 · Research notes on tensor border subrank**  
2026 年 12 月 8–18 日的研究记录。项目采用 AI 辅助推导与计算。文稿供独立审阅，一般有限矩形的精确满维判据仍开放。

对代数闭域上的 $a\times b\times c$ 张量，固定目标 $I_r$。哪些张量能通过三轴换基退化到 $I_r$？这些张量的 Zariski 闭包 $X_r^{(a,b,c)}$ 有多大？固定前两边后，第三边至少多大才能满维？

## 先读什么

[三轴必要界及证明](proof.md) 汇集了修订稿所引用的论证。令 $D=a+b+c-3r$，其中 $1\le r\le\min(a,b,c)$。按文稿的估计，满维要求

```math
rD+3r(r-1)/2+r(3r-2)\ge
\max\left\lbrace \left\lceil\frac{r(r+1)(5r+7)}{24}\right\rceil,
\left\lceil\frac{241r^3}{1152}\right\rceil\right\rbrace.
```

左侧较小时，两侧的差给出余维下界。满足该不等式的尺寸仍需另行判定。证明末尾另列双侧积分的加强估计。

**勘误** · v17 原稿的单轴截断联合公式已降为候选。截取部分层后，原匹配可能失去均匀边际。阅读旧稿时以[修订记录](index/12-18.md)和上面的合并正文为准。文件名中的 exact、final 和历史状态标签仅记录当时判断。

## 研究路线与原始证书

| 问题 | 阅读入口 |
|---|---|
| $r=4,5,6$ 的低维构造与排除、$7\times7\times17$ 分支 | [12 月 8 日](index/12-08.md) · [9 日](index/12-09.md) |
| $r\times r\times m$ 的首个满维尺寸、顶切片与 Hall 条件 | [10 日](index/12-10.md) · [11 日](index/12-11.md) |
| $r\times(r+s)\times m$，重点看 s1、s2 与联合切片 | [12 日](index/12-12.md) |
| 矩形渐近曲线、运输与多切口约束 | [13 日](index/12-13.md) · [14 日](index/12-14.md) |
| 端点整数计数、对称常数与有限尺寸过渡 | [15 日](index/12-15.md) · [16 日](index/12-16.md) |
| 三轴供体构造、逐点闭包与消元 | [17 日](index/12-17.md) |
| packing 反例、旗标计数、分数匹配与修订 | [18 日](index/12-18.md) |

索引按北京时间编排。共 549 个原始 ZIP 和 1 个独立 Python 文件。每项链接到原包或分卷，并列出直接包含的 Markdown。相同正文共用一份副本，共 665 份。历史正文中的相对路径以各自解压目录为准。嵌套压缩包保留在父包内。

## 复核

在仓库根目录使用 Python 3.9 或更高版本。以下两个脚本只需标准库。

```bash
python verify.py
python restore.py
```

第一条运行修订稿的矩估计、截断损失、旗标开支和数值比较检查。最后一项比较涉及候选式，算术成立仍需几何论证。第二条对照 [manifest.json](manifest.json) 检查所有原始文件的 SHA-256。两项检查均不代替数学审稿。

将最大的 s2 证书包从九个分卷还原到本地 restored 目录，执行一次

```bash
python restore.py --restore
```

脚本会拒绝覆盖已有文件。其余 ZIP 可直接解压。各阶段脚本的依赖和参数见对应原包。历史代码未经逐份执行，使用前请先审阅。

## 文献入口

[Biaggi、Chang、Draisma 与 Rupniewski，arXiv:2402.10674](https://arxiv.org/abs/2402.10674)，尤其是命题 6 的广义 Hilbert–Mumford 判据。本文对该判据的应用见合并正文第 1 节。

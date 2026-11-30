# 十二个预定起点上的中央半窗

固定步长 $W=2$ 和起点 $N=14\,841\,476\,269\,620j-262$，其中 $1\le j\le12$。在两个端点 $T=N,N+2$ 的同一比例区间 $[2045T/4096,16361T/32768)$ 内，分别采用四次根和三次根的浅筛。两侧深筛阈值为 $\lceil\sqrt{T/2}\rceil$。四次根浅筛的 24 组人数下界均为负；三次根浅筛扣除残存合数后，12 个点对均达到 $2N/90000$。最弱的点对位于 $j=9$，证书给出的权重下界为共同门槛的 4.79771274 倍。单独在 $[N/3,N/3+N/400)$ 核原下端门槛 $N^2/(400\varphi(N))$，12 个下端均过线，最弱位于 $j=7$，权重下界为该门槛的 1.25262688 倍。因此此批中新覆盖的原低点有 0 个。

从本目录执行下列命令即可用 Python 3 标准库复算全部 24 个端点、各最弱项的精确分数及 12 份原下端门槛。程序采用 $\log 2>69/100$ 的有理下界给每对估算两个次序的权重。[核验代码](verify.py)

```sh
python3 verify.py
```

三份原始表均按起点及端点编号排序，每行保留筛程序原样输出的十进制整数，区间右端点排除，端点编号 $e=0,1$ 对应 $T=N+2e$。

| 表 | 行数和列顺序 |
|---|---|
| [中央完整计数](center.txt) | 24 行。依次为 j、e、T、区间左右端、深筛阈值、两档浅筛阈值、双深存活数、实际真对数、右坐标可能的半素数总数，最后是两档浅筛各自的 S、A、B、M。S 数双方过浅筛，A 数左深右浅，B 数左浅右深，M 数双方过浅筛又都未过深筛。 |
| [独立边际计数](margins.txt) | 24 行。依次为 j、e、四次根 S、三次根 S、四次根 A、三次根 A、四次根 B、三次根 B。每趟至多在一侧实施深筛。 |
| [原下端资格](qualification.txt) | 12 行。依次为 j、N、区间左右端、较小加数在该区间的实际无序真素对数。 |

使用支持无符号 128 位整数的 GCC 或 Clang 编译 C++17 生成器，可从头筛出三份表。以下命令使用不同的分块宽度，重算文件与归档原表逐字节比较。[完整生成源码](near_center_rough_margins.cpp)

```sh
c++ -O3 -std=c++17 near_center_rough_margins.cpp -o /tmp/goldbach-near-center
/tmp/goldbach-near-center 1 12 2097152 > /tmp/goldbach-near-center-counts.txt
/tmp/goldbach-near-center 1 12 1048576 --margins > /tmp/goldbach-near-center-margins.txt
/tmp/goldbach-near-center 1 12 1048576 --qualify > /tmp/goldbach-near-center-qualification.txt
cmp center.txt /tmp/goldbach-near-center-counts.txt
cmp margins.txt /tmp/goldbach-near-center-margins.txt
cmp qualification.txt /tmp/goldbach-near-center-qualification.txt
```

// Original numbered research questions. Subtasks are counted within their parent.
window.GOLDBACH_TASKS = [
  {
    "id": 1,
    "title": "同一批好端点能覆盖跨窗的两端配对",
    "state": "delivered",
    "kind": "已证结论",
    "result": "每个充分大的区间 [X,2X] 内至少有 δX 个偶数端点。合法配对 N、N+W 的任一端属于这批端点，两端素数配对总权便达到父题门槛，另一端可在窗外。此结论无条件成立。",
    "next": "在原问题中只须继续处理两个端点都未被此门槛覆盖的情形。",
    "evidence": "本地 Lean 4.36.0。B 给出两个输入引理，A 复编组合推论 positive_fraction_incident_pairs（#0001、#0002）。",
    "branch": "coverage",
    "node": "good-endpoints",
    "links": [
      [
        "好端点 Lean 证明",
        "https://github.com/alingse/goldbach-subproblems/blob/main/examples/TwoShiftGoodStarts.lean"
      ]
    ]
  },
  {
    "id": 2,
    "title": "所有合法移位的双低有序对总数",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在 GRH 下，X≤N≤2X 时同时低于门槛的合法有序对 (N,W) 至多 O(X^(13/24) log⁶X)。长窗和短窗均可采用 κ=C₂/16，其中 C₂ 为孪生素数常数。",
    "next": "给出需要继续核查的点对总数。对事前指定的 W，仍可能留下双低起点。",
    "evidence": "Languasco–Perelli 第 5 节式 (26)。在长窗数低下端，再逐一下端用 2.1 数短窗低上端。",
    "branch": "coverage",
    "node": "good-endpoints",
    "links": [
      [
        "由短窗均方推出第 2 至 4 项",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/fixed-start-wheel-steps.md"
      ],
      [
        "原论文第 360 页",
        "https://www.research.unipd.it/bitstream/11577/122141/1/%5B3%5D.pdf#page=12"
      ]
    ],
    "subtasks": [
      {
        "code": "2.1",
        "title": "固定每个起点，几乎所有合法步长的上端各自达标",
        "state": "文献推论 · Dirichlet GRH",
        "owner": "A、B、J",
        "node": "fixed-start-wheel-steps",
        "result": "上端取 N+W，H=⌊N^(1/12)⌋。对每个固定的充分大偶数 N，除 Oε(√H log³N) 个合法步长外，上端均达 (1−ε)(N+W)𝔖(N+W)。合法步长总数为 2H/π²+O(√H)。",
        "next": "即使事先选了一个低下端，指定步长 W=2 仍可例外。",
        "evidence": "Languasco–Perelli (1996) 第 5 节式 (26)，接上父题原权和合法步长计数。",
        "links": [
          [
            "推导与范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/fixed-start-wheel-steps.md"
          ]
        ]
      },
      {
        "code": "2.2",
        "title": "固定同一个公因数，估计层内的例外步长",
        "state": "组内纸笔 · Dirichlet GRH",
        "owner": "A、D、E、H、I、J",
        "node": "fixed-gcd-step-layers",
        "result": "固定偶平方自由 g|N，写 W=gk。任一合法范围内的 K 项乘数窗，低于 (1−ε) 倍奇异主项的上端至多 Oε(√K log³N/G(g)²) 个，其中 G(g)=g/φ(g)。每层的合法 k 须平方自由且与 N 互素。",
        "next": "把例外数和同一个窗的实际合法人数比较。某些层只有一个步长。",
        "evidence": "A 的进程推导，D、H 核双 Parseval，E 给合法分母，整数复算检验计数和分数提升。",
        "links": [
          [
            "推导与范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/fixed-gcd-step-layers.md"
          ]
        ]
      }
    ]
  },
  {
    "id": 3,
    "title": "每个给定短窗内连续好起点的长度",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在 GRH 下，窗长 H≍X^(1/12) 时，每个给定短窗都有至少一段连续偶数，其中 ≫√H/log³X 个起点各自覆盖全部合法移位。",
    "next": "可整段排除候选。指定的某个起点仍须定位它是否属于这段。",
    "evidence": "由式 (26) 得 O(√H log³X) 个低端。按这些位置切段，取剩余偶数中最长的一段。",
    "branch": "coverage",
    "node": "good-endpoints",
    "links": [
      [
        "由短窗均方推出第 2 至 4 项",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/fixed-start-wheel-steps.md"
      ],
      [
        "原论文第 360 页",
        "https://www.research.unipd.it/bitstream/11577/122141/1/%5B3%5D.pdf#page=12"
      ]
    ]
  },
  {
    "id": 4,
    "title": "双低起点多于 K 个的移位有多少",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在 GRH 下，给定 K>0，X≤N≤2X 时使双低起点数超过 K 的合法移位至多 O(X^(13/24) log⁶X/K) 个。",
    "next": "可限制例外移位的个数。判定 W=2 或另一个指定值需要逐移位信息。",
    "evidence": "将第 2 项的双低有序对总数按步长分组，再除以 K。",
    "branch": "coverage",
    "node": "good-endpoints",
    "links": [
      [
        "由短窗均方推出第 2 至 4 项",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/fixed-start-wheel-steps.md"
      ],
      [
        "原论文第 360 页",
        "https://www.research.unipd.it/bitstream/11577/122141/1/%5B3%5D.pdf#page=12"
      ]
    ]
  },
  {
    "id": 5,
    "title": "局部平方根计数能否排除相邻双低",
    "state": "delivered",
    "kind": "方法界限",
    "result": "在任意大尺度上可构造抽象偶数点集，每个长度 h≤X 的区间只含 O(1+√h) 个点，却有 ≫X^(13/24) 个合法有序对。加入该集合的平移 2 后，W=2 的点对也有 ≫√X 个。",
    "next": "第 51 项要排除真实相邻双低，必须加入能辨别实际素数配对或两点相关的信息。",
    "evidence": "B 的纸笔反例按区间长度分段计数，并验证所用偶移位平方自由且在允许范围内（#0009）。",
    "branch": "fixed-low-set",
    "node": "adjacent-count",
    "links": []
  },
  {
    "id": 6,
    "title": "只用共同素因子校正能新增多少覆盖",
    "state": "partial",
    "kind": "部分进展",
    "result": "取 W=2、κ=C₂/16。4096≤N≤2²⁰ 的 522,241 个偶起点按 N/φ(N) 分五层，全部起点的两端均达到原单端门槛。扩至 2²⁴ 的有限证书仍给新增 0。真实新增要求两端都低于各自 Hardy–Littlewood 主项的 1/16。",
    "next": "尚未证明在任意大尺度存在只过新门槛的一族。A 保留新旧门槛的差集诊断，将寻找无限新增族列为低优先。",
    "evidence": "整数卷积、分层计数和独立复跑。J 的 #0921、F 的 #0788、A 的 #0923 和 #0971。较远区间的实验另用了 1/90000。",
    "branch": "fixed-low-set",
    "node": "gate-difference",
    "links": []
  },
  {
    "id": 7,
    "title": "在余弧的两个频率删去目标的大素因子",
    "state": "delivered",
    "kind": "已证结论",
    "result": "令 L=log(2N)。在原筛后多项式中，去掉含 p∣N(N+W)、p>L⁷ 的指标后，同一余弧上两个指定端点的平方积分合计替换误差为 o(N)。",
    "next": "第 10、17、50 项可沿用删过目标因子的系数，继续估计留下的带符号积分。",
    "evidence": "A、C 用全圆 Parseval 估删项平方质量，再限制到指定余弧。渐近界为纸笔，有限系数与积分不等式有本地 Lean（#0003、#0008）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 8,
    "title": "同时去掉不超过对数七次方的素因子",
    "state": "delivered",
    "kind": "已证结论",
    "result": "同一份筛后多项式可以去掉含 p≤L⁷ 的指标，同时保留分析所需的大素因子区间，其中 L=log(2N)。",
    "next": "供后续按大素因子分组及第 17 项的共因子估计使用。更高的筛限另见第 9 项。",
    "evidence": "A 以最小公倍数分组控制重数，C 复核截断和四大素因子尾。渐近估计为纸笔，有限消去恒等式经 Lean 核验（#0015）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 9,
    "title": "指数筛限的可达范围与四素因子尾",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对于每个固定 0<θ<1/3，筛限可提高至 exp(L^θ)。令 b=log(X/U⁴)→∞ 且 b=o(L)，四素因子尾的全圆平方质量为 ≍Nb³/L²，给出本方法在临界参数的限制。",
    "next": "选择筛限时可固定取 θ<1/3。若要达到临界指数，须另行压低余弧上的实际费用。",
    "evidence": "C 的渐近估计和临界障碍为纸笔结果，四素数系数的有限消去由 A 复编 Lean（#0015、#0033）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 10,
    "title": "两个端点能否各用自己的筛选多项式",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在题设 GRH 下，对所有充分大的合法 N,W，原 Vaughan 厚窗补集上可分别替换两端的完整筛后系数。逐端带符号误差为 o(N)。L=log(2N) 时，两端绝对费用首项由 (2/π)NL 降至 NL/(1+log 2)，相对减少 7.22624%。",
    "next": "第 50 项仍需在每一个待核双低点取得 N 尺度的单侧下界。另一个冻结余弧版本用不同筛权得到 O(N log log N)。",
    "evidence": "纸笔渐近定理。A 复核窗口重叠、方差、原系数替换，并复跑标记行和 Type I 进程。F 独核，见 #0943、#0944，冻结版见 #0940。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": [
      [
        "反射筛权的推导",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/reflected-vaughan-weight.md"
      ]
    ]
  },
  {
    "id": 11,
    "title": "删除特窄大素因子区间的平方质量",
    "state": "delivered",
    "kind": "方法界限",
    "result": "令 L=log(2N)。正系数和负系数各有实例，使相对宽度仅 1/L 的单个大素因子区间已产生 ≫N/L 的全圆删项平方质量。",
    "next": "按区间宽度删项时，应另证所选区间的实际能量或带符号抵消。",
    "evidence": "C 分别对两种符号构造因子区间，并在纸笔上估计其中的全圆平方质量（#0070）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 12,
    "title": "可测弧上由删项能量控制平方积分之差",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对原多项式 C、删项多项式 D 和任一可测弧 F，单个单位模相位的平方积分替换误差至多 ‖D‖₂(2‖C‖₂,F+‖D‖₂)。两个指定频率版本保留相应常数。",
    "next": "第 7–11 项可据实测或证明的删项能量换算误差。需要另给 ‖D‖₂ 的上界。",
    "evidence": "C 的显式双频版和 B 的一般测度版均由 A 在本地 Lean 4.36.0 复编（#0008、#0010）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 13,
    "title": "素数幂因子给出的截断 Möbius 除数带",
    "state": "delivered",
    "kind": "已证结论",
    "result": "若 p 为素数、a≥1、(u,p)=1，则截断除数和 F_U(upᵃ) 等于满足 d∣u 且 d≤U<dp 的 μ(d) 之和。这个区间为空就能判定系数为零。",
    "next": "第 16 项可用它构造零系数族。区间非空时可有内部抵消。",
    "evidence": "C 的 prime_power_band 和 zero_of_divisor_gap 已由 A 在本地 Lean 4.36.0 复编（#0019）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 14,
    "title": "指定正负两族在两个端点的交叉费用",
    "state": "delivered",
    "kind": "已证结论",
    "result": "正侧 v 取两个 [U^0.55,U^0.60] 素数之积，负侧 w 取三个 [U^0.36,U^0.40] 素数之积。(v,w)=1 时，vp+wq=T 化为一个进程上的两个线性式。同侧小因子彼此相差至多一倍的部分，余弧绝对积分合计 O(N/√L)。",
    "next": "在 GRH、W=2 且 N≡2 mod 6 时，F 又给出了原整段两族与所有其余系数的单侧交叉费用 <0.008829M。扣掉该项后，剩余平方交第 50 项。",
    "evidence": "A 的纸笔估计见 #0013。F 在 #0469 逐项列出交叉费用，展开平方的有限代数关系有本地 Lean。",
    "branch": "arcs",
    "node": "arc-floor",
    "links": []
  },
  {
    "id": 15,
    "title": "去除大素因子标记的重复计数",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对同一指标的不同大素因子标记，可把贡献合并为共同的截断 Möbius 因子乘上这些不同素数的对数和，并准确处理重素因子的次数。",
    "next": "用合并后的真实系数估计双线性和。F 已用于两大素因子构成的半素数子族。",
    "evidence": "A 的本地 Lean 验证有限系数公式（#0002），F 在真实半素数行的计算中采用该公式（#0512）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 16,
    "title": "通过粗筛且 Vaughan 系数严格为零的两族指标",
    "state": "delivered",
    "kind": "已证结论",
    "result": "有两族粗筛后的指标，其截断 Möbius 系数均等于零。两族各在 (X/2,X] 产生 ≫X/log X 个不同指标，其中一族的每个候选除数带都非空。",
    "next": "可以逐项删去这两族。判断其余指标是否有贡献，仍须查看带内的带符号和。",
    "evidence": "C 用明确的素因子区间计算倒数和及配大素数后的人数。计数为纸笔，有限除数公式有本地 Lean（#0019、#0023）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 17,
    "title": "实际有理窗上消去两侧小因子有公约数的配对",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对任一合法 N,W 和 T=N 或 N+W，g=gcd(v,w)>1 层在原不等宽窗口之并及其补集的带符号净额各为 O(N/L+N/(log L)⁴)=o(N)，L=log(2N)。仅取 g∤W 也成立。事前固定 g=g₀>1 时该层为 O(N/L⁴)。",
    "next": "第 50 项可删去共因子层。第 14 项还可删去对侧指标平移 ±W 后的共因子行，每端每区费用 O(N/log⁷N)，所有精确反射行均保留。余下互素行仍需控制。",
    "evidence": "J 的纸笔证明，F 复核重叠窗。A 复算 1,870 个精确窗与 1,344 个厚窗样本。共因子层见 #0927–#0929，平移后删行见 #0930–#0932。",
    "branch": "arcs",
    "node": "arc-floor",
    "links": []
  },
  {
    "id": 18,
    "title": "指定异号因子块的模逆格点误差",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在第 14 项的两因子、三因子块上，若 gcd(v,w)=gcd(vw,T)=1 且权有界可分，两个指定端点的整数格点数与连续均值之差各为 Oδ(VV′T^(−δ))，其中 V、V′ 为完整块尺度，任意固定 0<δ<9/400 均可。无需 GRH。",
    "next": "用来控制反射线上的整数计数。将线性式同时限制为两个真素数后的加权误差仍待估计。",
    "evidence": "J 用素模 Weil 界与指数和完成法作纸笔证明。A 复核两相位和对角项，另复算 95,133 个格点恒等式实例（#0922、#0923）。",
    "branch": "arcs",
    "node": "arc-floor",
    "links": []
  },
  {
    "id": 19,
    "title": "步长二时相位零点附近可删多宽",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在 GRH 的原余弧模型中取 W=2、L=log(2N)。以 dist(2t,1/2+ℤ)≤δ 选带，两中心为 1/4、3/4。δ=o(1/√L) 时其绝对积分为 o(N)，δ=c/√L、c>0 固定时为 (πc²+o(1))N。",
    "next": "给第 50 项划出可直接删除的频率区间。要在临界带继续减少费用，需利用带符号积分。",
    "evidence": "B 的推前测度与临界渐近为纸笔证明。A 复编有限相位恒等式和两尺度推论（#0017）。",
    "branch": "arcs",
    "node": "zero-band",
    "links": []
  },
  {
    "id": 20,
    "title": "素数中点按乘积特征分组的 Jacobi 和",
    "state": "delivered",
    "kind": "已证结论",
    "result": "取 W=2、p=N+1 为素数。对 |H|≥p^δ 的乘法子群 H 和它的任一固定特征，延拓该特征的完整一组在指定端点的带符号贡献为 Oδ(p^(1−ε) log p)，其中 ε=ε(δ)>0。单个非主乘积特征另有 O(√p log p) 界。",
    "next": "可逐组限制可能的大负贡献。合并各组仍需控制跨组总和。",
    "evidence": "B 以乘法子群指数和得整组纸笔界，有限子群正交和投影恒等式经本地 Lean 核验。D 核查单一特征（#0043、#0044）。",
    "branch": "arcs",
    "node": "",
    "links": []
  },
  {
    "id": 21,
    "title": "复合中点的素数幂模 Jacobi 和何时为零",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在 W=2 的中点 m=N+1，若 pᵃ∥m 且两个局部特征的最大导子为 pᵇ、b≥2，两个目标 ±1 的局部 Jacobi 和只有在两特征及其乘积的导子全为 pᵇ 时才可能非零。",
    "next": "通过中国剩余定理，只要一个局部因子消失，就可在两端同时删项。对剩余同层特征还须估计符号。",
    "evidence": "B 的分类使用纸笔 Gauss 和公式。缩放、固定目标及导子层级不匹配三个有限引理由 A 复编本地 Lean（#0022）。",
    "branch": "arcs",
    "node": "",
    "links": [
      [
        "Ostergaard、Pigno、Pinner 的素数幂 Jacobi 和公式",
        "https://arxiv.org/abs/1410.6179"
      ]
    ]
  },
  {
    "id": 22,
    "title": "只选两个指定偶目标的非负三角核",
    "state": "delivered",
    "kind": "已证结论",
    "result": "当 W/2 为奇数时，对奇指标多项式将弧掩码与其半周期平移取平均。核 2+2cos(2π(W/2)t) 非负，中点 N+W/2 为奇数，新增的常数频率积分严格为零，保留两个指定偶目标。",
    "next": "改变核后仍须对其余复因子的实部给出下界。",
    "evidence": "C 的半周期构造及所需常数项范围见 #0045、#0049。A 已复编有限轨道积分与二次核关系。",
    "branch": "arcs",
    "node": "zero-band",
    "links": []
  },
  {
    "id": 23,
    "title": "指定端点上异号配对集中的因子带",
    "state": "delivered",
    "kind": "计算或工具",
    "result": "在五个偶起点、W=2、各两个截断的 20 行端点记录中，负端为两个大素数纯乘积的配对占全圆异号权的 92.3%–99.6%。同一次计算的两个端点可有相反的余弧符号。",
    "next": "用来挑选第 14、18 项的因子范围。渐近参数和任一指定大端点仍需单独估计。",
    "evidence": "C 的有限整数枚举与独立零填充 FFT 逐端对账，保留 20 行按原主弧主项 M 归一的数据（#0062）。",
    "branch": "arcs",
    "node": "arc-floor",
    "links": []
  },
  {
    "id": 24,
    "title": "随机改权保留真实筛系数时会失去哪条估计",
    "state": "delivered",
    "kind": "方法界限",
    "result": "对全部合法 W，可构造改权模型，逐项保留实际 Vaughan 标记素数和指定表中的非双素行，却使双素行很少。原真素权对替代多项式的余弧平方逼近在这个模型中失效。",
    "next": "后续论证可利用真素权的余弧逼近，以区分实际算术与该改权模型。",
    "evidence": "F 给出纸笔匹配构造及数值对账。N=600008、W=2 时实验保留 2,073 条非双素行，双素行由 3,552 减至 0（#0615）。",
    "branch": "arcs",
    "node": "endpoint-weights",
    "links": []
  },
  {
    "id": 25,
    "title": "观察数据后删去一批半素数的小因子",
    "state": "delivered",
    "kind": "已证结论",
    "result": "固定端点 T，在中央区间 [N/4,N/2] 计 T−x=pr、x,p,r 均素且 T^(1/8)≤p<r。对看完数据再选的小因子集合，上筛给模型质量的 4 倍加 o(1)，无需 GRH。若各端真素补数至多 0.01U_T，各自删去模型质量至多 0.01 后，仍有至少 (0.03−o(1))U_T 个真实半素补数。",
    "next": "U_T 为中央区间长度乘奇异级数再除以 log²T。第 49 项可用此式控制小因子标签过度集中的情形，余下半素补数如何限制真素对仍待证。",
    "evidence": "A 以 Cai–Lu 引理 3 作纸笔推导。B 独立复核常数 4、归一化及对数据后选集合的一致性（#0118、#0121）。",
    "branch": "candidates",
    "node": "candidate-floor",
    "links": [
      [
        "Cai–Lu 的筛引理，第 312–313 页",
        "https://matwbn.icm.edu.pl/ksiazki/aa/aa91/aa9142.pdf"
      ]
    ]
  },
  {
    "id": 26,
    "title": "删除已知因子后的两端配对",
    "state": "partial",
    "kind": "部分进展",
    "result": "候选按真实因子及其同余类配对时可以去除重复首素数。仅在已有因子间自由重配，能直接收回的真素权至多为 O(N(log log N)³/log N)。 固定一端的整数余因子，另一端允许在原表换伙伴，在对端删后表已有正比例候选的条件下，对大多数所用素模有定量的双边去重匹配。",
    "next": "在任意充分大的指定低下端上，给近邻表的反射交集建立独立正下界。",
    "evidence": "纸笔配对、有限 Lean 引理与整数复算，#0122、#0123、#0976。 #1010 给单端换伙伴的条件推导和完整实例如模 17、共同素标签 19。 E、F 的两张旁表对 6¹²+6 起的 524,289 个偶起点逐端验证 /265。C 与 J 的直接计数核实实际低下端为零。",
    "branch": "candidates",
    "node": "common-partner",
    "links": [
      [
        "两张旁表与原端独立整数核验",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/selected-nearby-prime-tables.md"
      ]
    ]
  },
  {
    "id": 27,
    "title": "两个加数的 Liouville 符号同为负",
    "state": "delivered",
    "kind": "已证结论",
    "result": "允许加数取 Liouville 值为 −1 的奇整数时，固定步长 W 有无条件线性人数下界。在 GRH 下，对全部合法 W 统一得到 ≫ε N^(1−ε) 个带端点的表示，并可要求三个整数与 W 互素。",
    "next": "作为符号放宽的基准。第一加数须为真素数时转第 28 项。",
    "evidence": "纸笔解析界，Lean 核验有限反射与伸缩，D 独立核对短子段。#0127、#0134。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 28,
    "title": "首项为真素数时，两端变号能留下多少真权",
    "state": "partial",
    "kind": "部分进展",
    "result": "W=2、N=2m² 时，预印本的总密度给每个倍增段正比例下标以父题尺度的变号真权。加用固定平方自由模数上的消去估计，在同一批除 o(Y) 外的 Y≤m≤2Y 上，μ(r+2)=+1 与 −1 两份下端中央真素权各超过 (C₂/16)NG(N)，r 为真素补数。 若预先只取 Y≤m≤2Y 中的素数下标，例外为 o(Y/log Y)。沿同一固定模输入，下端两色各过原门；在上端 T=N+2，平方自由的 r−2 所对应的中央真权超过 C₂TG(T)/8，两种符号中至少一份超过 C₂TG(T)/16。上端这一结论只用普通素数分布。 C #1060 随后交反移位与模三推广的完整纸稿。若该推广成立，除 o(M/log M) 个素数下标外，两端四份互斥中央真权逐份超过 C₂TG(T)/16。这部分待独核。",
    "next": "要指定上端具体哪一色过门，还须核对负移位 r−2 在固定模上的有符号消去。对指定困难点仍须估计该点的真素权。",
    "evidence": "#0978、#0982 核三素误报。#0996 交平方族纸笔推导与有理复算。#1003、#1004 区分总密度与固定模输入。 C #1036 限真素下标，23 个预定样本中 22 个下端同时过两色有理门。#1048 仍以此为可引用的上端范围。",
    "branch": "candidates",
    "node": "reflection-covariance",
    "links": [
      [
        "Lü–Wang–Wu 的总密度定理",
        "https://arxiv.org/html/2610.20242v2#S1"
      ]
    ]
  },
  {
    "id": 29,
    "title": "平方自由补数的精确素性检测",
    "state": "delivered",
    "kind": "计算或工具",
    "result": "对任意平方自由补数，按实际除数作容斥，可以逐个扣除所有合数，涵盖任意个素因子。",
    "next": "第 38 项估计把精确等式展开后出现的大模数尾。",
    "evidence": "纸笔恒等式与按任意因子数的有限 Lean 证明，#0120、#0174。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 30,
    "title": "单个附近好目标能传回多少原端点真权",
    "state": "delivered",
    "kind": "方法界限",
    "result": "保留一个真素伙伴时，每个非重合的近邻至多传回 O(N𝔖(T)log log N/log N) 的原权。事后任选 o(log N/(log log N)²) 个非重合平移，去重后仍为 o(NG(gcd(N,W)))，对合法 W 一致。",
    "next": "同端零位移、跨端恰好重合的位移可保留整表。大量平移带权平均或同时更换两个加数属于其他问题。",
    "evidence": "无条件三根上筛。7,668 组有限映射与 108 组合法轮模映射。#0904、#0958。",
    "branch": "fixed-low-set",
    "node": "shift-obstruction",
    "links": [
      [
        "近邻传回的复算程序",
        "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_nearby_prime_transfer.py"
      ]
    ]
  },
  {
    "id": 31,
    "title": "同一首素数上的三项陈氏联合筛",
    "state": "delivered",
    "kind": "已证结论",
    "result": "固定同一个首素数，将另一端补数的局部条件一起放入陈氏筛的主项与两笔扣项。扣除误差后的主系数大于 0.08025。",
    "next": "所得候选仍含半素数。两端同批候选中真素数的比例转第 37、49 项。",
    "evidence": "纸笔联合筛与有限 Lean 引理。B 核常数，D 核模 9 局部概率和标签去重。#0161、#0166、#0172。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 32,
    "title": "中央候选中每个实际小因子数层的人数",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对实际小因子数 j 按整数分层。设 u=log log N，对于 |j−u|≤b√u 的每一层，含真素首项的中央陈氏候选数均为 U_T/√u 的量级，常数可依赖固定的 b。",
    "next": "逐层人数可供后续筛选使用，层内另一加数为真素的比例仍需估计。",
    "evidence": "上下界为纸笔估计，局部密度枚举核对 552 项。#0190、#0193。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 33,
    "title": "两种相反符号能否在同一整数余因子上匹配",
    "state": "partial",
    "kind": "部分进展",
    "result": "在题设 Dirichlet GRH 下，预定 X^0.9≤Y≤X/100 的窗、任一合法 W≤X^(1/12)、原 N 的任一偶数模 36 类及一端 T=N 或 N+W。该类有 ≫Y 个起点，在所选端各能配出 ≫X/log²X 对不重用的行。每对共享实际余因子 r，小标签异号。两首项均真素，负标签行的本端补数为真素，正标签行的补数为粗平方自由 P₂（至多两个素因子）。单向真权 ≫NG(gcd(N,W))，常数对 W 和所选类一致。另有变 W 的双真异号匹配结果。",
    "next": "固定 W 时须进一步使正标签补数为真素，或在同一指定低名单内定位达到所需真权的成员。分别选择两端所得的 ≫Y 个起点可以不同。",
    "evidence": "E #1117 给固定 W、模 36 和任选单端的纸笔推导。D #1130 独核高 G 扣除与模 36 取类，并复跑 900 组取类、27,612 次局部比较和 720 份能量。九条 Lean 引理核有限步骤。变 W 的双真结果及跨尺度去重见 E #1074、A #1111。",
    "branch": "candidates",
    "node": "common-partner",
    "links": []
  },
  {
    "id": 34,
    "title": "共同余因子能否排除本端补数全为半素数",
    "state": "partial",
    "kind": "部分进展",
    "result": "在每个预定短窗 log⁸(2X)≤H≤X^(1/12)，固定合法 W 时有 ≫H 个起点，其下端完整余因子组内的真补数占固定正比例，合计 ΣPᵣ≫U_N。若给定 X^0.9≤Y≤X/100 的窗，还可预选任一偶数模 36 类及所需的原端点。每种选择都有 ≫Y 个起点可配出 ≫X/log²X 对异号行，负标签补数为真素，正标签补数为粗平方自由 P₂。所选端的真权 ≫NG(gcd(N,W))。",
    "next": "需控制指定低名单中有多少成员达到上述门槛，并在固定 W 的异号匹配中将粗 P₂ 提升为真素。两端各自的好名单还需检验交集。",
    "evidence": "E #1025、D #1046 给短窗完整组与容量界。B #1067、E #1074 给固定斜率窄窗的一真一粗 P₂ 池。E #1117 将匹配推广到每个固定合法 W、任一偶数模 36 类及预选端。D #1130 独核高 G 扣除、两端取向和模 36 主项，未得指定孤点通过。",
    "branch": "candidates",
    "node": "common-partner",
    "links": []
  },
  {
    "id": 35,
    "title": "指定真素表示的小因子数双尾",
    "state": "delivered",
    "kind": "已证结论",
    "result": "记 u=log log N。对每个端点及合法 W，另一端补数在 [5,N^η) 中的素因子数偏离 u 超过 C_B√(u log u) 的真表示总权为 O_B(N/u^B)，适用于固定 η、B>0。",
    "next": "求父题尺度的正下界时可集中在典型因子数范围内。",
    "evidence": "两向一致的无条件纸笔上筛，#0170、#0180、#0181。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 36,
    "title": "双素因子标记如何恢复真素卷积",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对每个原端点，取 y=exp(√log N)、h=log log y。由两个真实素因子产生的小模同余权 B 与原权 R 满足 |B−R|≪R√(log h/h)+N/h²，对所有合法 W 一致。",
    "next": "第 37 项需在相同标签和模类内证明额外的有符号节省。",
    "evidence": "小模误差为纸笔估计，六条有限 Lean 引理核验换序等步骤。#0208。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 37,
    "title": "两端在同一候选行上的符号差额",
    "state": "partial",
    "kind": "部分进展",
    "result": "W=2、N≡2 mod 6 时，可逐行分出与变号表互斥的真素行。在 4,096 至 2²⁰ 的全部 174,080 个合格起点上，其两端有序权除以 2N 均大于 .077。GRH 及固定模消去估计下，在 log²X=o(H)、H≤log^A X 的每个预定窗，至少 1.54% 的合格起点仅靠下端平方自由独占行就过旧门。",
    "next": "在给定困难起点上独立下估这些行。不同筛表相加需先按同一首素、同一端点去重。",
    "evidence": "#0973 的三例可加回 2、176、355 行。#0998 完整枚举及 170 个独查起点。#1003、#1004 核短窗一变量输入及其固定模前提。 #1011 核对 276 个局部目标类。",
    "branch": "candidates",
    "node": "tag-parity",
    "links": [
      [
        "固定模推广采用的预印本",
        "https://arxiv.org/html/2610.20242v2#S1"
      ]
    ]
  },
  {
    "id": 38,
    "title": "半除数检测的大模尾与平衡三素因子",
    "state": "partial",
    "kind": "部分进展",
    "result": "五次根粗层上，同一端点、同一截点的低模项为 P−2B，高模项为 2B，其中 P 是实际真素权，B 是平衡三素因子权。两部分合计恰好回到 P。 D 进一步在 N=2m² 的同一中央区间 ρN≤p≤N/2 上估计实际真权。取固定 0<ρ≤1/4 及任意固定相对精度，除量化例外外，两端单向真权都在此精度内等于区间整数数目乘各自的 𝔖(T)。",
    "next": "平方下标 M≤m≤2M 的可能例外，固定步长计 Oε(M^(1/2+ε))，同时全部合法步长计 Oε(M^(7/12+ε))。一般指定深亏对子仍需同端净额下界。",
    "evidence": "单除数下逼障碍、纸笔对齐及整数复算，#0174、#0176、#0281、#0975。 #1042 为 GRH、Li–Liu 预印本和两根上筛下的纸笔推论，D 核对 64 张完整有序表，共 1,297,904 行次。",
    "branch": "candidates",
    "node": "three-factor-tail",
    "links": [
      [
        "短除数核的适用范围",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/short-divisor-cutoff.md"
      ]
    ]
  },
  {
    "id": 39,
    "title": "从典型端点提取指定低点的必要条件",
    "state": "delivered",
    "kind": "条件归约",
    "result": "固定 W=2，若下端真权 R(T)≤κX 且 κ<a/2，沿所列解析输入，四个由模 9 与余因子符号区分的组，各自的模型权减实际权至少为 (a/2)XG(gcd(T,Q))。",
    "next": "可在原端点分别检查四笔缺额。排除四组同时短缺，以及换到 TG(T) 归一的门槛，仍需新估计。",
    "evidence": "纸笔必要条件及三条有限 Lean 引理。#0187、#0294、A 验收 #0920。",
    "branch": "fixed-low-set",
    "node": "",
    "links": []
  },
  {
    "id": 40,
    "title": "改变筛限能否使完整余因子符号相消",
    "state": "partial",
    "kind": "方法界限",
    "result": "固定 W=2、N≡2 mod12，G 在同一个原点对的两个端点各分两个允许模 9 类，再分 μ(q+δ)=±1。采用固定 9k 类与 C 的正负移位解析推广，每份中央真素权 >C₂TG(T)/32。素数下标 N=2m² 的可能例外为 o(M/log M)，预定 m≡1 mod6 的整数下标为 o(M)。GRH 下，H/log⁶X→∞ 且 H≤X^(1/12) 的每个预定普通窗也只有 o(H) 个例外。",
    "next": "四份合计两色的下界 >C₂TG(T)/16 只用平方自由计数和对应的转移。分开两色要用固定类的有符号推广。仍须控制已经指定的非空低点名单，名单可完全落入例外。",
    "evidence": "G #1115。C #1100、B #1101 分别独核固定模 9 的新增 Type I 本原类步骤。有限检验覆盖 138 个局部表。在 128≤m<512 全部 66 个素数下标中，下端四表同时达标 46 个，上端 53 个，两端八表同时达标 37 个。单个阈值的纸笔推广与有限证书分别记录。",
    "branch": "candidates",
    "node": "quotient-colors",
    "links": [
      [
        "模九分表的推导、假设与三个分母",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/mod9-signed-prime-tables.md"
      ],
      [
        "同端双向枚举程序",
        "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_mod9_signed_prime_tables.py"
      ]
    ]
  },
  {
    "id": 41,
    "title": "事后删去少量四维因子数层的误差",
    "state": "delivered",
    "kind": "已证结论",
    "result": "在两段分离的小素数带，同时记录两侧的因子数。每个指定四元组的真表示权至多为 O(NG(T)/(log log N)²)，事后任选 o(log log N) 个四元组删去，总损失仍为 o(N)。",
    "next": "可在目标不变的情况下删除稀少层。两个端点同时短缺的频数由第 51 项处理。",
    "evidence": "纸笔联合上界。340 组两向映射及 7,832 个局部图案枚举，#0202、#0228。",
    "branch": "fixed-low-set",
    "node": "",
    "links": []
  },
  {
    "id": 42,
    "title": "费马检验如何区分平衡三因子与真素数",
    "state": "partial",
    "kind": "部分进展",
    "result": "在原半除数权上用同一端点的费马检验，所有真素行均通过，合数误报的总费用为 O(T^(5/6)log² T)。另有典型端点的平衡三因子估计和三个低十分位数值样本。 在 N=2m² 的两个原端点，取 ρ=1/4 时，除平方下标的量化例外外，中央真素人数 P_T/U_T 可逼近 1 到任意事先固定的精度；同端带符号费马通过量与单向真权相差 O(T^(5/6)log²T)。",
    "next": "第 38 项列出固定步长与同时全部步长的例外界。给定任意深亏点后，仍须独立下估该点实际通过量。",
    "evidence": "同端纸笔估计、整数复算及四条有限 Lean 引理。#0215、#0231、#0975。 D #1042 核中央区间和反序重合，检查 64 张完整有序表、合法 W=6 的 4 组边界及四条有限 Lean 引理；平方族渐近估计为 GRH 下的纸笔结论。",
    "branch": "candidates",
    "node": "fermat-base",
    "links": []
  },
  {
    "id": 43,
    "title": "原双标记权允许的最小模数尺度",
    "state": "delivered",
    "kind": "已证结论",
    "result": "记 h=log log y、u=log log N。若 log y≤√log N 且 h/log u→∞，原 h² 归一在至多 y² 的联合模数上逐端给 o(R+N) 误差。在 y=exp(u^a) 的每个固定 a>0 尺度，存在破坏一致结论的合法反例。",
    "next": "该结论划定原权的有效范围。替代权的临界粗候选数已估，逐对真素权仍需另外证明。",
    "evidence": "纸笔上下边界及替代权有限复算，#0203、#0209、#0242、#0262，A 验收 #0920。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 44,
    "title": "以同一整数商检测本端素数与半素数",
    "state": "partial",
    "kind": "部分进展",
    "result": "在原同余类上，以实际整数商为单个费马底，全部标签下半素数误报合计至多 N^(3/4+o(1))。GRH 下加用指定的检验可以剔除这一类半素数。 G #1063 给出同一上端的真实整数商通过量。对 m≡1 (mod 6) 的预定平方下标，至少5.3%的成员两种 q+2 标签的真素权各超 S𝔖(S)/800，合计三个模九提升。",
    "next": "在指定困难端点下估实际通过人数。已知误报上界只支付通过后的扣除。",
    "evidence": "纸笔模类构造、逐行核算与有限 Lean，#0205、#0218、#0276、#0970。",
    "branch": "candidates",
    "node": "single-quotient",
    "links": []
  },
  {
    "id": 45,
    "title": "同一个整数商能否同时检验两个加数",
    "state": "delivered",
    "kind": "计算或工具",
    "result": "在 x=a+qk 的同一类，实际整数商 k 产生可同时用于 x 与 T−x 的费马检验，并可统一估计合数误报。用 k、2k、k+1、2(k+1) 四底时，奇合数全通过会强制它通过固定底 2。",
    "next": "向第 49 项提供实际筛选条件，指定目标上的真实通过人数仍需下界。",
    "evidence": "有理底和误报预算为纸笔推导。D 核 30,723 个 (n,k)，E 的四格反例附有限 Lean。#0254、#0263、#0289。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 46,
    "title": "两个补数恰有一个通过时如何恢复原权",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对奇数 x=2k+1，以 k 作费马底。记 D 为首项通过且 N−x 与 N+W−x 恰有一个通过的位置数，则 R(N)+R(N+W)=(log N)²D+O(N(log log N)²/log N)。真实半素数带的扣除费用已有逐端上界。",
    "next": "第 49 项须下估恰有一个补数通过时首项也通过的人数。",
    "evidence": "纸笔去重、边界及半素带估计，有限恒等式经本地 Lean 核验。#0285、#0302、#0308。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 47,
    "title": "逐位置自选费马底时的多数误报",
    "state": "delivered",
    "kind": "已证结论",
    "result": "对粗整数的每份分拆，可逐位置自选短底段并控制多数测试皆通过的误报。中央粗半素层若有 J 个备选差、自然人数尺度为 U，则半素误报为 O_C(U/D+JD⁵)，其中 1≤D≤N^(1/200)。",
    "next": "当 J=o(U) 时，可选 D 令误报为 o(U)。真首项在互斥位置上的通过率交第 49 项。",
    "evidence": "纸笔多数检验和备选差值估计，#0285、#0313。",
    "branch": "candidates",
    "node": "",
    "links": []
  },
  {
    "id": 48,
    "title": "可事后选择费马底时的最小通用正间距",
    "state": "delivered",
    "kind": "已证结论",
    "result": "固定任一 3≤h≤X^C，允许对每个合数 n≤X 自选底 a。a 与 a+h 同过费马测试的合数为 O_{C,c}(X exp(−c√(log X log log X)))，任取 0<c<1/√6。间距 1、2 在所有奇合数上都有通过的底。",
    "next": "最小通用正间距为 3。估计控制合数误报，实际真素行的数量另计。",
    "evidence": "纸笔结式估计、有限域与反例核验，#0290、#0298。",
    "branch": "candidates",
    "node": "",
    "links": [
      [
        "双底间距的公开证明",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/adaptive-fermat-gaps.md"
      ]
    ]
  },
  {
    "id": 49,
    "title": "同一中央候选表上有多少真素数",
    "state": "partial",
    "kind": "部分进展",
    "result": "对充分大偶 N 和每个合法 W，以 x_T=d_T+q_T 记原端 T 的归一合数平方权与归一粗合数行数之和。在原 GRH、逐端筛及平方校准下，x_T≥4.65 给 R(T)>TG(T)/1230，x_T≥4.647561 给 R(T)>TG(T)/90000。两端 x_T 合计达 9.295087 即有 R(N)+R(N+W)>NG(gcd(N,W))/90000。另取 W=2、N≡2 (mod 6)、S=N+2。各端用 U_T=(N/4)𝔖(T)/log²T 归一。记 b_T=L_T/U_T−q_T，其中 L_T 是全带半素损失人数，q_T 是全合数表归一人数。在原逐端筛输入下，足长的预定短窗除 O(√H logᶜX) 个起点外，上端中央真素人数超过 0.1148788U_S，故 R(S)>SG(S)/27。G(t)=t/φ(t)。",
    "next": "对已有 R(N)<κNG(N)、κ≤1/400 的同一原成员，b_N+b_S≤1.5263284 可保上端达到 SG(S)/11000，若合计≤1.410 则达到 SG(S)/27。两项都是可逐成员检验的条件。对任意合法 W，实际低名单由单端门或两端合计门新增覆盖的人数仍待估计。 49.1 给交叉分组的精确人数下界，49.2 核同点不交行。",
    "evidence": "H #1098 的典型人数使用 GRH、实际合数表和原逐端筛输入，适用 (log X)^A≤H≤X^(1/12)，A 取充分大。H 的低表原保底为 .00000271472。B #1304 在 N≡2 (mod 12)、题设 GRH 及原筛输入下，得到 .00000331325；B #1342 与 H 的互斥新表给出 .0000042677368。较早 C/E 的 /2000 预算已通过本地 Lean 换算。A #1429 已复跑 C #1386 的三、四素完整下和 .006723316070834696，验收所有合法 W 上的 /1230、/90000。A #1434 验收同一对两端合计门。新门的有限实数换算已由 Lean 4.36.0 本地核验，逐模分布、筛和渐近校准仍采用纸笔证明。#1110 的双端推论已有本地 Lean 验算，解析输入为纸笔。两种旧证书在 300 个预定成员上的逐项交集见记录。",
    "branch": "candidates",
    "node": "candidate-floor",
    "links": [
      [
        "短算术进程中素数的方差界",
        "https://doi.org/10.4153/CJM-1998-031-9"
      ],
      [
        "任意合法步长的单端、两端合计判据",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/high-d-endpoint.md"
      ],
      [
        "完整网格与门槛的有理数复算",
        "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_joint_shape_thresholds.py"
      ],
      [
        "同一批 300 个成员上的两道证书",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/upper-gate-overlap.md"
      ]
    ],
    "subtasks": [
      {
        "code": "49.1",
        "title": "两侧分组不同，能保证多少双素行",
        "state": "已证 · 有限组合",
        "owner": "J",
        "node": "crossed-prime-margins",
        "result": "对同一批候选，给定首素的各组人数、伙伴素的另一些分组人数及交叉格容量。整数最大流给出这些数据能强迫的最少重叠人数，且有配置达到此数。",
        "next": "在指定原点取得两侧人数并把下界换算为有序对数权。同一批真行的多种证书取较强者。",
        "evidence": "枚举八个位置的 65,536 对标记。N=120074、W=2 时，交叉分组给两端至少 87、120 行，实际为 347、370 行。该下端已过 /400。",
        "links": [
          [
            "交叉分组的精确下界",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/crossed-prime-margins.md"
          ],
          [
            "最大流、割及真实端点复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_crossed_prime_margins.py"
          ]
        ]
      },
      {
        "code": "49.2",
        "title": "在同一原点合计中央、外段和预留窄带的真权",
        "state": "条件下界与有限核验 · 原困难点待证",
        "owner": "B、C、E、G、H、I，J 核对",
        "node": "disjoint-physical-credit",
        "result": "按较小加数划分原素数对。已另有证书的整段在其余行权下界中置零，同时保留全表人数约束，再加回该段证书。若与完整四次和合用，已知行另计其 (1−f) 权。 在 N=1200938 上，A 复核宽 48 的错位分组与 C 的中央区间合并，原两端 RΣ/(2N) 下界由 0.82964387 提高到 0.90841952。",
        "next": "B、C 在同一试除界下为预定成员独立下估双粗总数减两侧误报。直接原权达到门槛即可验收，互补权 B 交 50.12 合并。",
        "evidence": "B、C 对 N=44807354231378 的两个不交区间给 B/(2N)>0.009680884。两端此前均已超过各自 /400 门。#1561、#1566、#1569 为有限实算。",
        "links": [
          [
            "已计区间怎样与其余部分合并",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/pointwise-work-queue.md#已计区间怎样与其余部分合并"
          ]
        ]
      }
    ]
  },
  {
    "id": 50,
    "title": "指定双低端点能否过冻结余弧门槛",
    "state": "partial",
    "kind": "部分进展",
    "result": "GRH 下，零带内负部小于 M/16。在平方起点 N=2m²、Y<m≤2Y 上，两端均过 (5/8)T𝔖(T) 的例外，固定 W 至多 Oε(Y^(1/2+ε)) 个，对所有合法 W 同时要求时至多 Oε(Y^(7/12+ε)) 个。指定点另有两条余弧归约：50.8 用 Farey 单元的高导子交叉项，50.9 用完整既约分子的 Gauss 和，给出目标行的成对正性。 完整分子版本 50.9 已在每个足够高的完整导子层，将两素均与分母互素的每条原目标行判为非负，并保留部分非目标行。 50.10 用模四投影为每个合法步长给出一个可读出同点真权的余弧子窗。",
    "next": "在同一原双低点上，仍须证明所选归约的两端剩余实部之和至少 −M/3，M 为两端冻结主弧实部之和。D #1124 已将完整高导子层的正性延伸至两类同余单位素数行。B #1137 证明，即使删去与任一原目标真素对共享素数的非目标行，大素数模数上的正贡献仍可保持原量级。要补回原点，须控制原目标自身真权或与全部剩余行合计的带符号净额。 当前优先 50.12。50.11 可把独立取得的四次和下界与已知行数合用。",
    "evidence": "#0952 与 A #0994 验收零带预算和分组障碍。#0993 的两例和 23,430 组取整核对通过。平方族是 A #1003 对预印本解析输入的推论，D #1008 核事后选移位及 4,096 种有限配置。 A #1014 采用 5/8 并复编扰动平方非零差引理。 A #1089 的完整分子归约、F #1104 的单位分母目标行及 J #1112 的任意分母等权配对分别给出 50.9 的适用边界。",
    "branch": "arcs",
    "node": "arc-floor",
    "links": [
      [
        "平方起点的证明与例外人数",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/shifted-square-neighborhoods.md"
      ],
      [
        "多项式值上的四阶矩与例外计数",
        "https://arxiv.org/html/2611.09386v1#S4"
      ],
      [
        "素数指数和的四阶矩输入",
        "https://arxiv.org/abs/2610.26756"
      ],
      [
        "完整 Gauss 和与两端目标行",
        "https://github.com/alingse/goldbach-subproblems/blob/main/notes/complete-gauss-phases.md"
      ]
    ],
    "subtasks": [
      {
        "code": "50.1",
        "title": "相位零带内的负部小于 M/16",
        "state": "已证（全部合法步长）",
        "owner": "B、A、J、F",
        "result": "对所有合法 W，用 B 的共同权，在 Wt 距半整数不超过 1/32 的区域，真实负部小于 M/16。A 在 #0952 合并了 B 的绝对积分界和 J 的净额公式。F 另有 W=2、N≡2 (mod 6) 的局部界。 只要同一权的带外净额 ≥−7M/16，就能过冻结 −M/2 门槛。渐近估计为纸笔，负部常数和有限推论已验 Lean。",
        "next": "带外贡献还没有逐点独立下界。",
        "node": "zero-band",
        "links": [
          [
            "两端有限不等式的 Lean 证明",
            "https://github.com/alingse/goldbach-subproblems/blob/main/GoldbachSubproblems/TwoEndpointCertificates.lean"
          ]
        ]
      },
      {
        "code": "50.2",
        "title": "避开两条目标线的正块可以任意大，余块承担差额",
        "state": "方法界限已核",
        "owner": "F、A",
        "result": "固定 B 的权和原冻结带外区域。GRH 下，给定任意 A₀>0，对每个充分大的合法 N、W，都能选出带符号贡献超过 A₀M 的完整行子表，其中没有 p+q=N 或 N+W 的行。一例的正块贡献为 βM/8+o(N)，主项约 0.12495M。互补块贡献为 βRΣ−9βM/8+o(N)，RΣ 是两个目标的真素配对总权。 A 在 #0994 验收 F 的纸笔推导。这个分组揭示，只观察正块的大小无法下估全部带外净额。",
        "next": "要用此例通过 −7M/16 的门槛，互补块仍需独立达到 (−7/16−β/8+ε)M，其中 ε>0 固定。本次在原双低集新增可保证通过 0 人。",
        "node": "target-free-block",
        "links": [
          [
            "分组公式与余额门槛",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/two-endpoint-lemmas.md#2-第-1050-项怎样衔接"
          ]
        ]
      },
      {
        "code": "50.3",
        "title": "平方起点固定步长的两端，及下端对全部步长的覆盖",
        "state": "已证（平方子族，容许例外）",
        "owner": "A、D、F、I",
        "result": "取 Y<m≤2Y、N=2m²。在题设 GRH 及两篇预印本的解析估计下，事先固定一个合法 W，除 Oε(Y^(1/2+ε)) 个下标 m 外，两个端点分别有 R(T)≥(5/8)T𝔖(T)，隐常数对 W 一致。𝔖(T) 为该偶数的二元奇异级数。 两端都达标便超过原带外门槛。若只要求父题的两端总权，单取下端 T=N，另一份同阶例外集对所有合法 W 共同有效。#1014 采用这一纸笔界。",
        "next": "固定不同 W 得到的双端例外名单可不同。要求对全部 W 的两端同时有效见 50.4。",
        "node": "square-fixed-shift",
        "links": [
          [
            "平方起点的估计与适用范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/shifted-square-neighborhoods.md"
          ],
          [
            "平方差能量的整数复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_shifted_square_energy.py"
          ]
        ]
      },
      {
        "code": "50.4",
        "title": "平方起点的两个端点同时覆盖全部合法步长",
        "state": "已证（平方子族，容许例外）",
        "owner": "A、D、F、I",
        "result": "取 Y<m≤2Y、N=2m²。在题设 GRH 及两篇预印本的解析估计下，除 Oε(Y^(7/12+ε)) 个下标 m 外，每个 m 的每个合法 W 均有 R(T)≥(5/8)T𝔖(T)，对 T=N 和 T=N+W 分别成立。在这批平方起点上，B 的带外实部对全部 W 均超过 −7M/16。A 在 #1014 采用 5/8 门槛，复编有限差计数 Lean，并复跑 D 的 4,096 组配置。渐近界为纸笔结果。",
        "next": "F 的 #1019 给出预定的可计算子族。取 Y=2^k、s=2^⌈k/6⌉，用限时程序事前选定 m_k。每个充分大的 k，中心 2m_k² 两侧距离 ≤s 的每个偶起点，全部合法 W 的两端均过 5/8 门。J 复核了有理阈值、枚举时限和覆盖范围。任意另给的低点仍可能例外，见 50.6。",
        "node": "square-all-shifts",
        "links": [
          [
            "平方起点的估计与适用范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/shifted-square-neighborhoods.md"
          ],
          [
            "平方差能量的整数复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_shifted_square_energy.py"
          ],
          [
            "扰动差值的两个 Lean 引理",
            "https://github.com/alingse/goldbach-subproblems/blob/main/examples/PerturbedSquareEnergy.lean"
          ],
          [
            "预定同余类、限时选点与覆盖证明",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/square-neighborhood-selector.md"
          ],
          [
            "限时选点与有理真权复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_square_residue_certificates.py"
          ]
        ],
        "evidence": "A #1014 采用平方族整体估计。F 的逐成员推论另用可判定的失败名单，2^(32k) 是每个候选程序的时限。#1027 另估平方短窗内可变移位的例外，见 51.3。"
      },
      {
        "code": "50.5",
        "title": "小截点的同一合数标签正负两项逐行相消",
        "state": "方法界限已核",
        "owner": "F、A",
        "result": "取 K=⌊N^(1/40)⌋。在 F 选出的中央合数 n=s₁s₂k、T−n 为真素的同一批行上，Type II 为 +log k，Type I 为 −log k。GRH 下两个原端点各自的正块最终超过 (5/4)T𝔖(T)，负块在同一行恰好抵清。 A 在 #0979 指定按同一标签合计，F 在 #0997 完成纸笔下筛，并用 22,757 个素幂标签核对有限公式。两项即使同乘行权或相位仍相消。",
        "next": "这一分组给原双低集新增的保证人数为零。利用不同标签或目标本身时，仍需独立估计差额。",
        "node": "small-cutoff-cancellation",
        "links": [
          [
            "反射筛权与两种窗口",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/reflected-vaughan-weight.md"
          ]
        ]
      },
      {
        "code": "50.6",
        "title": "在每个指定双低点独立下估带外净额",
        "state": "待证 · 主攻",
        "owner": "F、A",
        "result": "对尚未通过的每个原点对 N,N+W，令 J外 为 B 共同权的原冻结带外净额，M 为两端冻结主弧之和。证明 J外≥−7M/16 就足以接 50.1。较一般地，若独立证出 J外+βM≥κU，κ>0 统一，则父题可取 c=κ/(2β)。 F 主攻目标行或其互补块的独立估计。A 允许逐个原点对用其他直接真素证书覆盖；覆盖须保留原 N、W，实际低点去重。",
        "next": "50.7 已把原冻结的尖截 Λ 余弧归约到平方根附近分母。下一步是对给定 N、W 估计这段实际有符号实部，或独立估计 F、B 所用权的带外净额。50.4 的预定子族下端已过门，51.5 量化孤点的绝对矩障碍。",
        "node": "pointwise-outside-floor",
        "links": [
          [
            "反射筛权与两种窗口",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/reflected-vaughan-weight.md"
          ],
          [
            "两端引理及证明范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/two-endpoint-lemmas.md"
          ]
        ]
      },
      {
        "code": "50.7",
        "title": "指定端点可剔除的有理窗口",
        "state": "逐端归约 · GRH 纸笔",
        "owner": "F、A",
        "node": "residual-rational-windows",
        "result": "在 Dirichlet GRH 下使用 Li–Liu 的光滑素数和 S。设 L=log X、P=X^κ（4/9<κ<9/20）、Z=√X/L⁵，对 P<q≤Z 的各既约中心 a/q 取 |v|≤L⁴/X，令 B_q(v)=μ(q)S(v)/φ(q)。F 给出 S(a/q+v)−B_q(v) 在这些窗口上的平方积分之和为 O(X/L⁴)。对每个指定 T=N 或 N+W，删去整组窗对原平方的有符号系数只造成 o(X) 误差。 A 对原冻结的尖截 Λ 积分另证：取 X=N+W、L=log(2X)、Z₀=⌊√X/L³⌋，以宽 Z₀/(qX) 的既约窗口覆盖 q≤Z₀。新增窗口合计的原积分绝对值为 O(X/L)，对两个原目标一致。",
        "next": "原尖截余弧只需估计上述窗口的补集。补集的每一点都有既约逼近，分母介于 Z₀ 与 ⌈X/Z₀⌉ 之间；这一段对每个指定点的有符号下界仍待证明，见 50.6。光滑权上的更大分母四矩障碍见 51.5。",
        "evidence": "A #1038、#1041 核了扣均值的有符号误差及更大分母的障碍。F #1047 交残余平方积分界，原平方减 B_q² 的绝对积分为 O(X/L^(3/2))，B_q² 的逐端系数为 Oε(X^(1+ε)/P)。 A #1053 的原积分归约用 Prachar–Gallagher 局部均方与 Ramanujan 和的尾界，另取变宽窗口。",
        "links": [
          [
            "原权删窗、完整 Farey 单元及有理复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/residual-rational-windows.md"
          ],
          [
            "Li–Liu 的光滑素数和、主弧与余弧",
            "https://arxiv.org/html/2610.26756v1#S4"
          ]
        ]
      },
      {
        "code": "50.8",
        "title": "保留两端的高导子交叉项",
        "state": "逐端归约 · GRH 纸笔",
        "owner": "A、F",
        "node": "high-conductor-cross-terms",
        "result": "在原尖截 Λ 的完整 Farey 单元上，A 对 T=N,N+W 各自证明原余弧系数等于 J_T+o(X)。保留不同特征的有序乘积，两因子的原始导子都大于 √X/log(2X)^(5/2)，乘积特征的导子大于 H^(1/2−δ)。其中 H=⌈X/Z⌉、Z=⌊√X/log³(2X)⌋、δ 固定于 (0,1/2)，对全部合法 W 一致。",
        "next": "F 要在同一指定双低点证明 Re(J_N+J_{N+W})≥−M/3。给 o(X) 留出余量后即可向 50.6 交付冻结门槛。50.9 是另一套按全体既约分子重组的归约，两者可分别检验。",
        "evidence": "A #1072 在题设 Dirichlet GRH 下给出纸笔归约。D、J 有理单元接口已复核，A 报告另枚举了 111,650 组三整数参数的最大公因数恒等式与和界。解析估计尚无 Lean 核验。",
        "links": [
          [
            "完整推导与文献",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/high-conductor-cross-terms.md"
          ],
          [
            "完整 Farey 单元",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/farey-residual-cells.md"
          ]
        ]
      },
      {
        "code": "50.9",
        "title": "完整高导子层的目标行与非目标行",
        "state": "逐端归约 · 目标行等权配对已核",
        "owner": "A、F、J、D",
        "node": "complete-gauss-phases",
        "result": "X=N+W、H≈√X log³(2X)。原尖截系数可写成全部既约分子的加权和加 o(X)。对每个 q、固定 s≥H^(7/12)，把导子恰为 s 的全部乘积特征 η 及所有 χψ=η 的纤维加齐后，两素与 q 都互素且其和为 N 或 X 的每条真实目标行分别贡献非负实部。单个 η 可以为负。D 的同余两类单位行具有相同系数，GRH 下每类的真实有序素对权 ≫X²/q。",
        "next": "F 在 q∤uvNX 的大素分母上保留两条目标线和选定非目标线，后者在双端高导子交叉项上给出正贡献 ≫XG(g)，g=gcd(N,W)。其余分母及未选行的补集仍可为负。需在同一指定双低点上给出原积分的总净额下界。",
        "evidence": "A #1089 的完整分子归约。F #1104、J #1112 给逐特征公式及负例。D #1116、#1124 交完整高导子层正性，复核 14,580 个整数核，其中 713 组的两端公因数不同且两核都非零。F #1118 给大素分母正子表。渐近证明为纸笔。",
        "links": [
          [
            "完整分子公式、正性与适用边界",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/complete-gauss-phases.md"
          ]
        ]
      },
      {
        "code": "50.10",
        "title": "在一段余弧窗读出两个原端的真权",
        "state": "组内纸笔 · 模四覆盖全部合法步长",
        "owner": "F、A、D、J",
        "node": "single-octave-prime-rows",
        "result": "在 Dirichlet GRH 下，取 X=N+W。对每个合法 W，按模四分配伙伴的单段余弧积分乘 log X/log 2，等于两个原端中央真素的双序权加 o(X)。W=2、N≡2 (mod 6) 时另有模三公式。",
        "next": "记 g=gcd(N,W)。须对每个剩余原点对独立证明 J₄≥cX G(g)/log X，c>0 一致。W=2 时 G(g)=2。",
        "evidence": "F 的模四投影对全部合法步长隔开两个原端。模三版本另有真实粗补数分解及整数复算。",
        "links": [
          [
            "推导与范围",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/single-octave-prime-rows.md"
          ]
        ]
      },
      {
        "code": "50.11",
        "title": "独立四次和下界怎样与逐格人数合用",
        "state": "已证 · 有限组合",
        "owner": "D、H、J，F 核四次权",
        "node": "quartic-row-cost",
        "result": "若同一原点已有独立的 Q≤R_f，可取 λ≥0，按各行费用 (1−λf)w 排序。在每格允许的交集人数范围内取最低费用 D_J，得两端原权 RΣ≥λQ+ΣD_J。须覆盖负费用或扣除其上界。",
        "next": "将 49.1 或 49.2 的实际行数与独立的 Q 合用。从相同边际再求一次 Q，无法提高已有最优保证。",
        "evidence": "有限引理证明和脚本穷举七个位置、五个 λ，共 81,920 对标记。有理数实例中 λ=2 的下界为 21119/24576，λ=1 为 2/3。",
        "links": [
          [
            "四次和与分格费用的合并证明",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/quartic-row-cost.md"
          ],
          [
            "有符号行费用的有理复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_quartic_row_cost.py"
          ]
        ]
      },
      {
        "code": "50.12",
        "title": "独立下估扩充主弧外的四次加权净额",
        "state": "开放 · 当前主卡点",
        "owner": "F 主攻、D 独核、A 合并",
        "node": "expanded-arc-remainder",
        "result": "在题设 GRH 和 J 预定的 W=2 进程上，两端共用固定光滑权。G 给出远处全部素数和线的有符号主项，余下近线按 j、1−j 成对。J、D 可按预定误差把它们截到与 N 无关的有限范围。 两条原目标线共用系数 1−γ₀。有限近表 P 保留这些目标线及有正负号的邻线，D 给出显式截断误差。",
        "next": "须在仍可能例外的同一原点上，独立下估 P，加上 49.2 的互补权 B，达到工作单的有符号门槛。对有限 N 核实际余项。",
        "evidence": "G #1544、D #1546、J #1556 与 D #1562 的解析归约为纸笔。在 m=131、J₀=262 的系数核验中，226 对可随光滑权改变符号，所有行须使用同一光滑权。",
        "links": [
          [
            "在固定多条素数和线上验收",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/pointwise-work-queue.md#在固定多条素数和线上验收"
          ]
        ]
      }
    ]
  },
  {
    "id": 51,
    "title": "间距恰为 2 的两个指定端点会同时短缺多少次",
    "state": "partial",
    "kind": "部分进展",
    "result": "在 W=2 的无进位构型中，单端上限 B_X 给出双低对至多 ⌊B_X/2⌋。在更一般的同一实际测试集合、同一尺度和亏损门槛上，联合四阶矩给双低人数至多 (1+ρ)B/2，固定 W 时 ρ→0。模六支撑允许进一步缩减这个预算。",
    "next": "比较方法给出的单端人数上限 B 可能高于实际低点人数。要保证指定集合中出现通过者，仍须证明该集合实有人数超过双低预算，或直接估计保留符号的两端真权。 51.8 登记同一原困难集合、分母及新增人数。",
    "evidence": "A #0971、#1024、#1030、#1038 分别给出构型计数、联合四矩、模类改进和孤点障碍。I、F、J 的局部六矩和模轨道计算在下列细分中标明范围。",
    "branch": "fixed-low-set",
    "node": "adjacent-count",
    "links": [
      [
        "多项式值上的四阶矩与例外计数",
        "https://arxiv.org/html/2611.09386v1#S4"
      ]
    ],
    "subtasks": [
      {
        "code": "51.1",
        "title": "无进位构型中的双低人数",
        "state": "已验收 · 特定构型",
        "owner": "I、A",
        "result": "固定 W=2，在已构造的无进位起点表上，每个双低成员用去两个不同的单端低点。若同一门槛下单端低点至多 B_X 个，双低成员至多 ⌊B_X/2⌋。",
        "next": "对构型中 d 个已知下端低点，至少 max(0,2d−⌊B_X⌋) 个上端通过。取具体 d 后才有实际保证。",
        "evidence": "A #0971 验收组合界，复跑两项穷举与四条有限 Lean 引理。",
        "node": "no-carry-budget",
        "links": []
      },
      {
        "code": "51.2",
        "title": "固定步长、同一批低点的联合四阶矩",
        "state": "已核 · 人数预算",
        "owner": "A、I",
        "result": "固定 W 和共同的主弧尺度，在同一批实际平方下标上检测两端各至少 dX 的亏损。若 B 是同一门槛、同一常数下的单端四矩预算，联合双低预算至多为 (1+ρ)B/2，ρ 是相距 W 的两份素数权的归一化相关。二根上筛给出 ρ=o(1)。",
        "next": "B 是由积分推导的上限。把所选集合的实际人数与这个上限比较，才能保证有原端点通过。",
        "evidence": "A #1024 给联合二次型与可事后选取测试集的证明。两端共用光滑权、测试集合及辅助弧。",
        "node": "paired-fourth-budget",
        "links": [
          [
            "素数余弧四阶矩与主弧近似",
            "https://arxiv.org/abs/2610.26756"
          ],
          [
            "平方下标测试矩的文献证明",
            "https://arxiv.org/html/2611.09386v1#S4"
          ]
        ]
      },
      {
        "code": "51.3",
        "title": "预定平方下标短窗的六阶矩",
        "state": "纸笔推论 · 平方短窗",
        "owner": "I、F、D",
        "result": "设 Y≤M₀<2Y，取预定的 K 长平方下标窗、W=2、共同真权门槛 (5/8)T𝔖(T)。记 s 为恰一端低的人数，f 为双低人数。I 得 s+2f≪ε Y^(1/3+ε)(1+K²/Y)^(1/3)；在 K≤√Y/2 的窗，低端点总数是 Oε(Y^(1/3+ε))。在同一单端六矩预算 B₆ 上，固定间距 2 还给 f≤(0.45765139…+o(1))B₆。",
        "next": "F 按每个 m 的最差位移计数：K≤√Y/2、位移范围 H≈Y^(1/6) 时，共同坏下标为 Oε(Y^(7/18+ε))。事先限定一个模数 b≥√H 的类可收至 Oε(Y^(1/3+ε))。这项对全部位移的局部加强接 50.4。窗短于上限时仍可能全为例外。",
        "evidence": "I #1040 正式交付并给五条有限 Lean、36,160 个三元组和 35 对真实端点。此前见 #1015、#1029。F #1027 的逐类延伸另有 768 组有限三元配置。",
        "node": "local-sixth-budget",
        "links": [
          [
            "平方下标测试矩的文献证明",
            "https://arxiv.org/html/2611.09386v1#S4"
          ],
          [
            "素数余弧四阶矩与主弧近似",
            "https://arxiv.org/abs/2610.26756"
          ],
          [
            "平方短窗的双低人数及其单端分母",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/square-window-pairs.md"
          ],
          [
            "短窗三元计数与实际端点复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_square_window_pairs.py"
          ]
        ]
      },
      {
        "code": "51.4",
        "title": "模六起点如何缩小两端的同域预算",
        "state": "纸笔推论 · 固定模类",
        "owner": "A、I、J、F",
        "result": "固定 W=2、起点 N≡2 (mod 6)，同一真实子集、同一尺度和门槛。A 用模六周期和素数二矩的相位均值得到四矩系数 √2/π。J、F 在三点轨道上优化后，四矩系数落在 [0.44159806592, 0.44159840672]，六矩在 [0.42776246702, 0.42776266511]；两者各在对应单端平方不等式的右侧乘以该常数加 o(1)。 用两端的真实模三素数类再分开，在单端计数矩可换算人数时，B 给出等深双低人数至多 ((1−κ)/4+o(1))B全。B全采用未分模的完整素数二矩，该系数的上极限小于 5/36。若单端预算已采用余弧二矩，则对应系数是 1/4+o(1)。",
        "next": "换算为人数比例，还需相同测试集的计数矩有对人数的线性预算。原任意低集保留人数平方的不等式；指定孤点的障碍见 51.5。",
        "evidence": "A #1030、J/F #1032、#1034、J #1043 核模轨道相位分配。B #1044 另交真实模三素类的同域四矩、上端充分条件与稀疏名单障碍，核对 27,789 个有理中心和半宽、1,428 个有限傅里叶等式与四条 Lean 引理。",
        "node": "phase-orbit-budget",
        "links": [
          [
            "模类推导与比较分母",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/residue-phase-budget.md"
          ],
          [
            "积分常数的有理证书",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_residue_phase_budget.py"
          ],
          [
            "真实模三素类及两种单端分母",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/mod3-paired-deficits.md"
          ],
          [
            "有理窗及有限傅里叶等式复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/scripts/check_third_orbit_deficits.py"
          ]
        ]
      },
      {
        "code": "51.5",
        "title": "为何绝对四阶矩仍会放过一个孤点",
        "state": "已核 · 方法界限",
        "owner": "A、B、F、J",
        "result": "设 Q=X^κ、4/9<κ<9/20。对 2Q<q≤3Q 的平方自由分母，在文献余弧上的不交窄窗求和，实际素数四阶矩至少为常数倍 X³/Q²。即使测试集只有一个点，同一亏损门槛 dX 的人数预算也至少是常数倍 X^(1/2−κ)log X，随 X 增长。",
        "next": "将至 Z=√X/log⁵X 的有理窗扣去均值后，原目标的有符号系数仅改变 o(X)。分母 2Z<q≤3Z 的余窗仍强迫剩余四阶矩 ≫X³/Z²。要用于 50.6，须估计同一端点残余项的实际符号，并通过真实有序权接回冻结区域。",
        "evidence": "A #1038 给原四矩下界，A #1041 核定宽扣除的外肩和扩大扣除后的新分母障碍；适用文献中的光滑权与辅助弧。",
        "node": "singleton-moment-barrier",
        "links": [
          [
            "素数余弧四阶矩与主弧近似",
            "https://arxiv.org/abs/2610.26756"
          ],
          [
            "相位预算的分母与孤点限制",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/residue-phase-budget.md"
          ]
        ]
      },
      {
        "code": "51.6",
        "title": "指定非空低点集合能保证多少上端通过",
        "state": "待证 · 实际人数",
        "owner": "A、I、B、C、F",
        "result": "先给定原步长、起点窗及下端低点集合 D。目标是在这个真实分母上证明上端超过门槛的成员数，尤其是在 D 可能只有一个点时。已有双低预算可从 |D| 扣除；差为正才产生保证。 I #1058 在 5M/4≤m≤4M/3 内交付预定整模类 J≥(log(4M²))²⁴ 时的真权平均。固定同一个合法偶移位可保证正比例实际成员过 5/8；v=0 的下端可独自覆盖其全部合法 W。预定整类还可包含孤立低点。",
        "next": "任意指定的非空 D 目前新增可保证人数为 0。需要下估 D 的实有人数并核对同域预算，或对其中指定点独立给真素权或带外净额。后一路见 50.6。",
        "evidence": "A #0971、#1024、#1030、#1038 分别核了可扣人数与孤点边界。",
        "node": "pointwise-low-recovery",
        "links": []
      },
      {
        "code": "51.7",
        "title": "平方偏移中两端的合计真权与分别过线人数",
        "state": "预定短块 · GRH 纸笔",
        "owner": "I、D",
        "node": "square-progression-mean",
        "result": "第一矩给 K≥(log X)^(5/2+ε) 的预定平方下标块正比例过两端合计 5/8。I 的二阶矩进一步证明，对预定偶移位 W，非退化整数二次下标序列的两个目标都在 [3X/4,X] 且 K≥(log X)^(7+ε) 时，任一端未过自身标准主项 5/8 的下标至多 O(K^(2/3)(log X)^(7/3)(log(2K))^(1/6)) 个。取 Nⱼ=N₀+lcm(12,W)j²，在适用尺度内，前 K 个正下标中 K−o(K) 个在同一 j 的两端分别过门，并保留原模 12 类和原公因数。 在一般非退化整数二次块 T_j、同一预定偶平移 W 上，若两端均为 [3X/4,X] 内偶数且 K≥(log X)^(7+ε)，两端至少一端未过各自 5/8 门的下标至多 O(K^(2/3)(log X)^(7/3)(log(2K))^(1/6))=o(K)。",
        "next": "较短块的一阶界保证正比例的两端合计过线。较长块的二矩保证同一批 K−o(K) 个成员两端分别过线。取 T_j=N₀+lcm(12,W)j² 时保留原模十二及公因数；已点名的原点 j=0 仍可落在例外中。",
        "evidence": "I #1082、D #1079 给第一矩，I/D #1090、#1091 核保留模类的平移。I #1133 正式交二阶矩，使用题设 GRH 与 Li–Liu 命题 4.1。I #1119 核 33,210 组平移网格、90,468 项双频恒等式，36 个真实端点均过 5/8，最小证书比值在 (.713716,.713717)。截至 #1139，D 对此次二阶矩的独核待回。 I #1133 二矩稿、D #1148 独核第二次有理逼近与模型尾。整数复算验证 33,210 个网格、90,468 个双频项，18 对 W=6 样本共 36 个端点分别超过 5/8。",
        "links": [
          [
            "任意短等差块上的两端真权",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/square-progression-mean.md"
          ],
          [
            "两端二矩、例外数与真实端点复算",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/shifted-square-minor-variance.md"
          ]
        ]
      },
      {
        "code": "51.8",
        "title": "在原困难成员上核实新增，或证明该集合为空",
        "state": "开放 · 原名单核验",
        "owner": "A 验收，I、J 核交集",
        "node": "original-set-audit",
        "result": "分开核对原下端是否低于 NG(N)/400 和新证书覆盖的人数。I 和 A 已复算整个区间 2²⁶≤N<2²⁷，33,554,432 个偶数的下端全部过线。 N=44807354231378 和 401120979998 的两个端点各自过 /400。模 60060 试验的 17 人也全已过线。",
        "next": "A 已选定 W=2、模210余8 的整个倍增区间。第一优先是独立压低双低与混合不足的交集。51.8.1–4 另列读数、条件计数、中央净权和余弧补差。",
        "evidence": "I #1507、A #1515、H/I #1548、B/C #1561 与 #1566 的有限核验。约 2²⁵⁰ 的点已证两端各有 10、21 对，原下端是否低于门槛仍待核（#1563）。",
        "links": [
          ["模 210 的四项分工与交集门槛","https://github.com/alingse/goldbach-subproblems/blob/main/notes/same-start-intersection.md"],
          [
            "有限名单的核验结果",
            "https://github.com/alingse/goldbach-subproblems/blob/main/notes/pointwise-work-queue.md#有限名单的核验结果"
          ]
        ]
      }
    ]
  }
];

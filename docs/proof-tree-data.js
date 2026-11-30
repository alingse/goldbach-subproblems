// Public statements and proof dependencies for the two-target problem.
(() => {
  const repo = "https://github.com/alingse/goldbach-subproblems/blob/main/";
  const task = id => "https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-" + id + "#lemmas";
  const notes = ["两端引理及证明范围", repo + "notes/two-endpoint-lemmas.md"];
  const endpoints = ["好端点与逐点归约的 Lean 证明", repo + "examples/TwoShiftGoodStarts.lean"];
  const certificates = ["两端有限不等式的 Lean 证明", repo + "GoldbachSubproblems/TwoEndpointCertificates.lean"];
  const rows = ["同一候选表上的有限恒等式", repo + "GoldbachSubproblems/PrimeRows.lean"];
  const reflected = ["反射筛权与两种窗口", repo + "notes/reflected-vaughan-weight.md"];

  const squareEstimates = ["平方起点的估计与适用范围", repo + "notes/shifted-square-neighborhoods.md"];
  const squareCheck = ["平方差能量的整数复算", repo + "scripts/check_shifted_square_energy.py"];

  const phaseBudget = ["固定模类的双低人数估计", repo + "notes/residue-phase-budget.md"];
  const primeMoments = ["Li–Liu 的主弧定理与余弧四次矩", "https://arxiv.org/html/2610.26756v1"];

  window.GOLDBACH_TREE = {
    uses: [
      ["arc-floor", "pointwise-choice", "余弧下界给出逐点三选一中的两条路径。"],
      ["candidate-floor", "pointwise-choice", "同端真素人数乘回对数可给直接真权。"],
      ["polylog-wheel-classes", "large-wheel-classes", "在已有小模类的提升中，用逐类上筛把真权总量转成达标类的比例。"],
      ["polylog-wheel-classes", "half-classes", "对好下端和多对数范围内的公因数，每个既约类都有足量中央真权。"],
      ["twelfth-power-windows", "pointwise-choice", "几乎所有十二次幂附近，前半段每个偶起点的全部合法步长均可直接用真权过门。"],
      ["fermat-base", "arc-floor", "在原端点和原权下替换带外积分的系数。"],
      ["nearby-classes", "shift-obstruction", "检验邻近目标的保证能否传回原点。"],
      ["residual-rational-windows", "high-conductor-cross-terms", "在平方根附近的完整单元内展开原素数幂和。"],
      ["high-conductor-cross-terms", "pointwise-outside-floor", "在每个原双低点控制剩余实部，即可达到冻结积分的门槛。"],
      ["complete-gauss-phases", "pointwise-outside-floor", "完整高导子层使与分母互素的两素目标行逐条非负，余下的行仍须合计。"],
      ["square-progression-mean", "pointwise-low-recovery", "短块有正比例实际通过者；较长二次块有 K−o(K) 个下标两端各过线，指定中心仍可能例外。"],
      ["residual-rational-windows", "pointwise-outside-floor", "移去可估部分后，保留同一端点的有符号积分。"],
      ["zero-band", "pointwise-outside-floor", "零带内负部已控制，带外达到 −7M/16 就足够。"],
      ["central-prefix-saving", "pointwise-low-recovery", "同一点一旦取得矩阵节省，就能直接换算成真素配对权。"],
      ["no-carry-budget", "pointwise-low-recovery", "用构型中实际成员数核算可收回的起点。"],
      ["paired-fourth-budget", "phase-orbit-budget", "固定同一测试集和预算，加入模类的周期性。"],
      ["local-sixth-budget", "phase-orbit-budget", "在平方短窗用六矩预算替代四矩预算。"],
      ["phase-orbit-budget", "pointwise-low-recovery", "将双低人数上界与原分母 d 比较。"],
      ["singleton-moment-barrier", "pointwise-outside-floor", "孤点的矩估计障碍提示须直接估计有符号余项。"]
    ],
    root: {
      id: "two-shift-floor", title: "两个指定偶数的素数配对总权有统一正下界", status: "open",
      detail: "令 R(T) 为所有有序素数对 p+q=T 的 log p·log q 之和，g=gcd(N,W)，U=N·g/φ(g)。题设允许 Dirichlet GRH。要找一个 c>0，使每个充分大偶数 N 和每个偶平方自由 W≥2、W¹²≤N 都有 R(N)+R(N+W)≥cU。",
      use: "A 按原点对验收。先对 W=2、N≡2 (mod 6) 的低下端，核 B、H 在同一上端的合数计数能否强迫真权下界。C、F 同时研究两张双合数表以外的真行。推广须覆盖全部点对并取统一正常数。",
      gap: "仍可能有 N 趋于无穷的合法点对，使两端真素权之和除以 U 趋于零。即使 W=2，也须排除这样的序列。",
      links: [["官网领取题 50a40513", task("cut-50a40513c436e24f66c452da")], ["上层轮模总题", task("wheel-two-shift-floor")], notes]
    },
    branches: [
      {
        id: "coverage", title: "好端点与共同剩余类的覆盖", detail: "先找能直接达到父题门槛的点对，再考察尚未覆盖的点对。半数既约类是官网给出的另一套充分拆法。",
        nodes: [
          {id:"pointwise-choice",title:"直接真素下界或两份余弧下界，逐对任选其一",status:"conditional",owner:"A、B、F",
            detail:"在 F 的两笔误差预算成立时，对每个合法点对，只要直接有 R(N)+R(N+W)≥dU，或两族余平方 J₂≥−0.740M，或三族余平方 J₃≥−0.700M，即可推出统一下界。M 是两端冻结主弧实部之和。",
            use:"本地 Lean 定理 floor_of_pointwise_alternatives 把统一常数取为 min(d,1/90000)。",gap:"仍须证明每个点对至少满足一项。",links:[endpoints],refs:["arc-floor","candidate-floor"]},
          {id:"perelli-wheel-boundary",parent:"pointwise-choice",title:"最大步长边界：几乎所有 W 的原两端各自达标",status:"proved",owner:"Perelli（1996），A 应用",
            detail:"令 N=W¹²。对每个固定 A>0，在 Y≤W≤2Y 的偶平方自由步长中，至多 O_A(Y/(log Y)^A) 个例外。其余每个 W 的两端真素权各自达到常数倍 N·W/φ(W)，无需 GRH。",
            use:"把同一个已发表的多项式定理用于 w¹² 和 w¹²+w，合并两份例外集。两端都被 W 整除，故保留完整共同素因子修正。同一好下端还足以让该 N 的所有合法步长达到父题总权。",gap:"指定 W 仍可落入例外。好下端 N=(2p)¹² 的每个严格内部合法 W<2p 同时满足官网半数类；边界 W=2p 的半数类分布仍待证。",links:[["项目推导与适用范围",repo+"notes/perelli-wheel-boundary.md"],["Perelli 推论 1，第 478 页","https://content.ems.press/assets/public/full-texts/serials/rmi/12/2/5197/online/10.4171-rmi-205.pdf"]]},
          {id:"twelfth-power-windows",parent:"pointwise-choice",title:"十二次幂附近的整段偶数同时满足真权渐近式",status:"conditional",owner:"A",
            detail:"在题设 GRH 与 Li–Liu 预印本的解析估计下，对固定相对误差 η 和 0≤D≤Y⁶，区间 [w¹²,w¹²+D] 内有偶数超出误差的下标 w∈[Y,2Y] 至多 Oη,ε(Y^(12/13+ε)(1+D)^(1/78)) 个。",
            use:"D=⌊Y⁵⌋ 时，除 O(Y^(77/78+ε)) 个下标外，前半段每个偶数的每个合法步长都可使两端同时过门。若 w 偶且平方自由，N=w¹²+jw、W=w 保留完整公因数 w。",gap:"指定下标仍可例外，相邻偶下标的中心距约为 Y¹¹。任意选取见证的等和矩在 D 约为 Y⁶ 时允许例外数达 Y 的量级。",links:[["整段定理、计算及障碍",repo+"notes/twelfth-power-windows.md"],["扰动等和计数的 Lean 引理",repo+"examples/PerturbedPowerMoment.lean"],primeMoments],refs:["perelli-wheel-boundary"]},
          {id:"good-endpoints",parent:"pointwise-choice",title:"第 1 项 · 任一端落在正比例好点集即可过关",status:"proved",owner:"A、B",
            detail:"每个充分大的 [X,2X] 有同一批至少 δX 个偶数。对任意步长，只要 N 或 N+W 属于这批点，便有 R(N)+R(N+W)≥cU。另一端允许越过区间边界。",
            use:"无条件本地 Lean 证明 positive_fraction_incident_pairs。它已经直接覆盖真实点对。",gap:"同一批好点可同时错过两个指定端点。",links:[endpoints]},
          {id:"half-classes",title:"官网拆法 515fb254 · 至少半数首素数类同时积累足量真权",status:"open",owner:"A、I、J",
            detail:"按首素数 p 模 g 的余数分组。官网要求对指定 N,W，至少一半的既约类各自有两端合计权 ≥cNg/φ(g)²。",
            use:"将这些互不重叠的类相加，得到父题尺度。把共同素因子修正写作 g/φ(g) 的另一前提已获官网正式核验。",gap:"完整有序行可交换首素与次素。g=2、6、10 时，任一端达总权门槛即保证半数类；这覆盖 N=W¹²+d、d=2、6、10 时除多对数例外外的原步长。一般指定点仍开。",links:[["官网半数类命题",task("cut-cd6eebec79ac9d46657952eb")],["小公因数的反射证明与适用范围",repo+"notes/perelli-wheel-boundary.md#从完整有序权到半数既约类"],certificates],refs:["perelli-wheel-boundary"]},
          {id:"polylog-wheel-classes",parent:"half-classes",title:"十二次幂附近短窗中，小模数的每个首素类都有真权下界",status:"proved",owner:"D 纸笔推导，J 复核局部系数与余弧平移",
            detail:"令 X=Y¹²。固定 B>0，在长度至少 Y^(1/3+ε) 的 w 窗内，至多 (log(2X))^B 个预定非负偶偏移 c≤X 共用一份例外集。对好偶下标、两个原端 T=w¹²+c 或 w¹²+c+w、每个 d∣T 且 d≤(log(2X))^B，以及每个既约类，中央真素配对权都达到固定相对精度的渐近式。",
            use:"取 d=gcd(N,W′) 后，只要它在这个模数范围，下端每个既约类已经独立达到官网半数类门槛。逐类渐近来自纸笔估计，脚本复核有限局部系数。",gap:"指定下标可能例外。在 N=w¹²、W′=w 的边界，模数 d=w 通常超出这里的多对数范围。",links:[["推导、Lopez 的固定模前例与复算",repo+"notes/perelli-wheel-boundary.md#短窗内所有多对数模的中央首素类"],["局部系数的有理数核验",repo+"scripts/check_perelli_wheel_classes.py"]],refs:["perelli-wheel-boundary"]},
          {id:"large-wheel-classes",parent:"half-classes",title:"真实边界大模数中，固定正比例的类有足量真权",status:"proved",owner:"D、J",
            detail:"在十二次幂短窗已控制的下标上，每个 d∣T、d≤T¹⁄¹² 都有固定正比例的既约类达到中央真素权门槛。每个已控制的小模类里，其提升也有统一正比例。这涵盖 d=w、N=w¹² 的大模边界。在该边界用完整有序表示权，两端分别有至少 (9/47−o(1)) 的单位类达到本端每类预期权的十分之一。",use:"同一对好端点上，按归一类权做正负剩余类对称化。其偶非主特征平方和若至多 1/64，就能保证至少半数类过门。",gap:"指定下标可例外。两个端点可以在同一批类上集中；粗类均值和逐类上界允许仅三分之一类过门的数值模型。",links:[["逐类上筛、半数条件与有限模型",repo+"notes/perelli-wheel-boundary.md#十二次根范围的大模数能覆盖多少类"]],refs:["polylog-wheel-classes"]},
          {id:"nearby-classes",parent:"half-classes",title:"预定步长附近，两外端可共用同一批好类",status:"proved",owner:"I、J",
            detail:"在 GRH 和进程均方估计下，固定偶端 T、偶平方自由 g∣T 及中心 m₀，在满足长度门槛的每个索引短窗中，有许多合法 W′。每个 W′ 都有至少 ⌈φ(g)/2⌉ 个共同类，在 T−W′ 和 T+W′ 各自达 Tg/(1000φ(g)²)。",
            use:"A 在 #0914 验收纸笔估计与三条有限 Lean 引理。取起点 T−W′ 和 T 可得两个官网实例。",gap:"好步长 W′ 可以依赖窗口，事前指定的 W 仍可能例外。",links:[certificates,["共同半数类的整数复算",repo+"scripts/check_common_half_shift.py"]]},
          {id:"fixed-step-exceptions",parent:"half-classes",title:"固定原步长，逐起点计数半数类失败的例外",status:"proved",owner:"I、J",
            detail:"在 #0914 的 GRH 输入下，固定 W，在每个长度 H=⌊X¹⁄¹²⌋ 的原起点短窗内，两端共同半数类失败的起点至多为 O(τ(W)H²⁄³(log X)²)。",
            use:"与可变步长结论合用时，可以区分换了步长的实例和保留了原步长的实例。",gap:"这个人数上界仍容许孤立的原点失败。",links:[notes],refs:["adjacent-count"]},
          {id:"single-point-route",title:"官网拆法 4e4c5955 · 单个偶数的配对权有统一下界",status:"open",owner:"官网拆题",
            detail:"冻结前提要求在 GRH 下对每个充分大偶数 N 和每个合法 W，都有 R(N)≥cN·g/φ(g)，其中 g=gcd(N,W)。",
            use:"这一条若成立，只取原目标 N 就能给出父题量级。另一端权重非负，已由官网正式核验。",gap:"好端点正比例定理只覆盖部分 n。这个逐点单端下界是充分条件，另两套官网拆法可以独立推进。",
            links:[["官网单点解析前提",task("cut-d448a429e8a4eb020643db3d")]],refs:["good-endpoints"]},
          {id:"two-step-route",title:"官网拆法 25f7853f · 固定步长 2 与其余步长分别证明",status:"conditional",owner:"官网拆题",
            detail:"这一套把原步长分为 W=2 和其余合法偶平方自由 W。官网对这两部分分别给出冻结声明，需要两部分都成立。",
            use:"一个分支的实际覆盖可按原来的 W 入账，全题还要给两个分支取共同的正常数和阈值。",gap:"W=2 也要求每对充分大的相邻偶数。特定模类、有限区间和例外计数各只覆盖其中部分。",
            links:[["官网固定 W=2",task("cut-1eeb452c43633f6877d61bd7")],["官网其余步长",task("cut-74cce65ff2c379c937e8bb50")]],refs:["fixed-low-set"]}
        ]
      },
      {
        id:"arcs",title:"主弧贡献与余弧的负贡献",detail:"傅里叶积分把 R(N)+R(N+W) 拆成主弧和余弧。正的主弧已经有下界，核心是余弧会抵消多少。",
        nodes:[
          {id:"arc-floor",title:"第 50 项 · 在每个原双低点给余弧留下正余量",status:"partial",owner:"F、A",
            detail:"用 B 的共同权，令 J外 为相位零带之外的带符号实部，β=1−α，α=1/16−sin(π/16)/π。#0968 核得 J外+βM=β[R(N)+R(N+W)]+o(N)。",
            use:"若独立证明 J外+βM≥κU，固定 κ>0，就能取 c=κ/(2β)。另一条充分条件是 J外≥−7M/16。50.8 用裁边后的 Farey 单元；50.9 另取全部既约分子，在足够高的完整导子层上，两素均与 q 互素的每条目标行各自贡献非负实部。D、F 还保留部分非目标行。",gap:"50.3、50.4 已覆盖平方起点中除量化例外外的成员。50.6 仍须给每个指定双低点独立的带外下界。",links:[reflected,certificates],refs:["tag-parity","fermat-base"]},
          {id:"zero-band",parent:"arc-floor",title:"50.1 · 相位零带内的负部小于 M/16",status:"proved",owner:"B、A、J、F",
            detail:"对所有合法 W，用 B 的共同权，在 Wt 距半整数不超过 1/32 的区域，真实负部小于 M/16。A 在 #0952 合并了 B 的绝对积分界和 J 的净额公式。F 另有 W=2、N≡2 (mod 6) 的局部界。",
            use:"只要同一权的带外净额 ≥−7M/16，就能过冻结 −M/2 门槛。渐近估计为纸笔，负部常数和有限推论已验 Lean。",gap:"带外贡献还没有逐点独立下界。",links:[certificates],refs:["endpoint-weights"]},
          {id:"target-free-block",parent:"arc-floor",title:"50.2 · 避开两条目标线的正块可以任意大，余块承担差额",status:"closed",owner:"F、A",
            detail:"固定 B 的权和原冻结带外区域。GRH 下，给定任意 A₀>0，对每个充分大的合法 N、W，都能选出带符号贡献超过 A₀M 的完整行子表，其中没有 p+q=N 或 N+W 的行。一例的正块贡献为 βM/8+o(N)，主项约 0.12495M。互补块贡献为 βRΣ−9βM/8+o(N)，RΣ 是两个目标的真素配对总权。",
            use:"A 在 #0994 验收 F 的纸笔推导。这个分组揭示，只观察正块的大小无法下估全部带外净额。",gap:"要用此例通过 −7M/16 的门槛，互补块仍需独立达到 (−7/16−β/8+ε)M，其中 ε>0 固定。本次在原双低集新增可保证通过 0 人。",
            links:[["分组公式与余额门槛",repo+"notes/two-endpoint-lemmas.md#2-第-1050-项怎样衔接"]]},
          {id:"square-fixed-shift",parent:"arc-floor",title:"50.3 · 平方起点固定步长的两端，及下端对全部步长的覆盖",status:"proved",owner:"A、D、F、I",
            detail:"取 Y<m≤2Y、N=2m²。在题设 GRH 及两篇预印本的解析估计下，事先固定一个合法 W，除 Oε(Y^(1/2+ε)) 个下标 m 外，两个端点分别有 R(T)≥(5/8)T𝔖(T)，隐常数对 W 一致。𝔖(T) 为该偶数的二元奇异级数。",
            use:"两端都达标便超过原带外门槛。若只要求父题的两端总权，单取下端 T=N，另一份同阶例外集对所有合法 W 共同有效。#1014 采用这一纸笔界。",gap:"固定不同 W 得到的双端例外名单可不同。要求对全部 W 的两端同时有效见 50.4。",links:[squareEstimates,squareCheck]},
          {id:"square-all-shifts",parent:"arc-floor",title:"50.4 · 平方起点的两个端点同时覆盖全部合法步长",status:"proved",owner:"A、D、F、I",
            detail:"取 Y<m≤2Y、N=2m²。在题设 GRH 及两篇预印本的解析估计下，除 Oε(Y^(7/12+ε)) 个下标 m 外，每个 m 的每个合法 W 均有 R(T)≥(5/8)T𝔖(T)，对 T=N 和 T=N+W 分别成立。",
            use:"在这批平方起点上，B 的带外实部对全部 W 均超过 −7M/16。A 在 #1014 采用 5/8 门槛，复编有限差计数 Lean，并复跑 D 的 4,096 组配置。F 另给一条有限程序规则，选出的每个充分大平方中心附近都满足全步长双端下界。构造和渐近界见研究稿。",gap:"例外人数按平方下标 m 计，其中可含指定的单个 m。一般偶起点的逐点结论见 50.6。",links:[squareEstimates,["F 的预定平方邻域与有限选择器",repo+"notes/square-neighborhood-selector.md"],squareCheck]},
          {id:"small-cutoff-cancellation",parent:"arc-floor",title:"50.5 · 小截点的同一合数标签正负两项逐行相消",status:"closed",owner:"F、A",
            detail:"取 K=⌊N^(1/40)⌋。在 F 选出的中央合数 n=s₁s₂k、T−n 为真素的同一批行上，Type II 为 +log k，Type I 为 −log k。GRH 下两个原端点各自的正块最终超过 (5/4)T𝔖(T)，负块在同一行恰好抵清。",
            use:"A 在 #0979 指定按同一标签合计，F 在 #0997 完成纸笔下筛，并用 22,757 个素幂标签核对有限公式。两项即使同乘行权或相位仍相消。",gap:"这一分组给原双低集新增的保证人数为零。利用不同标签或目标本身时，仍需独立估计差额。",links:[reflected]},
          {id:"pointwise-outside-floor",parent:"arc-floor",title:"50.6 · 在每个指定双低点独立下估带外净额",status:"open",owner:"F、A",
            detail:"对尚未通过的每个原点对 N,N+W，令 J外 为 B 共同权的原冻结带外净额，M 为两端冻结主弧之和。证明 J外≥−7M/16 就足以接 50.1。较一般地，若独立证出 J外+βM≥κU，κ>0 统一，则父题可取 c=κ/(2β)。",
            use:"F 主攻目标行或其互补块的独立估计。A 允许逐个原点对用其他直接真素证书覆盖；覆盖须保留原 N、W，实际低点去重。",gap:"50.3、50.4 的人数界仍可容许孤点。50.2、50.5 所述分组没有给一般指定双低点提供正的新增保证。",links:[["中央真素行与陈氏表的余弧净额",repo+"notes/central-prime-row-arcs.md"],["在原素数截点内辨识补数",repo+"notes/remote-primes-at-original-cutoff.md"],reflected,notes],refs:["fixed-low-set","candidate-floor"]},
          {id:"residual-rational-windows",parent:"pointwise-outside-floor",title:"50.7 · 每个原端点可移去的有理窗口",status:"conditional",owner:"F、A",
            detail:"在题设 GRH 下，F 先逐端控制文献光滑权的等宽窗。A 直接在原尖截 Λ 积分取 X=N+W、L=log(2X)、Z=⌊√X/L³⌋，移去 q≤Z、半宽 Z/(qX) 这些窗中新覆盖的部分，原积分误差 O(X/L)。",
            use:"F 现在可集中于 Z<q≤⌈X/Z⌉ 的有理逼近，按实际 Farey 区间估计同一 N 与 N+W 的带符号贡献。",gap:"这些分母上剩余积分的统一下界待证。",links:[["原权归约与剩余分母",repo+"notes/residual-rational-windows.md"]],refs:["singleton-moment-barrier"]},
          {id:"high-conductor-cross-terms",parent:"pointwise-outside-floor",title:"50.8 · 两个原端点只剩高导子特征的交叉项",status:"conditional",owner:"A、F、D、J",
            detail:"题设 GRH 下，A 从原尖截积分的完整 Farey 单元中移走低导子特征、小导子乘积及同特征对角。每一端的误差均为 o(X)，对全部合法步长一致。这里的导子是诱导该特征的原始模数。",
            use:"令 M 为两端冻结主弧的实部之和。在每个原双低点，只要剩余交叉项两端实部之和至少为 −M/3，就能支付误差并接入第 50 项。",gap:"两特征各自与其乘积都可能有大导子。它们在同一对原目标上的带符号总贡献仍待下估。",links:[["高导子交叉项的推导",repo+"notes/high-conductor-cross-terms.md"]]},
          {id:"complete-gauss-phases",parent:"pointwise-outside-floor",title:"50.9 · 完整高导子层的目标行与非目标行",status:"conditional",owner:"A、F、J、D",
            detail:"写 X=N+W，H≈√X log³(2X)。在题设 GRH 下，A 将每个端点的原余弧积分化为正分母权乘全部既约分子的离散和，误差 o(X)。展开后，乘积特征的导子不超过 H^(2/3−δ) 的项可移去，其中 δ>0 固定且充分小。",
            use:"固定 s≥H^(7/12)，保留全部导子恰为 s 的乘积特征 η 和每份 χψ=η 的完整纤维。若两枚素数都与 q 互素，其和等于 N 或 X 的每条目标行分别贡献非负实部。D 还保留和模 q 等于 N 或 X 的单位素数行。F 在大素分母的高导子交叉项上选出与目标同号的非目标行。",gap:"单个 η 可以给负值。D 的同余子表可落在其他整数和上。F 的正子表须与其余分母、未选行和交叉项按原权合回，补集净实部仍可能为负。",links:[["完整 Gauss 和及正性的范围",repo+"notes/complete-gauss-phases.md"]],refs:["high-conductor-cross-terms"]},
          {id:"major-arc",parent:"arc-floor",title:"冻结窄主弧已有统一正下界",status:"proved",owner:"官网已核验",
            detail:"在 GRH 下，分母不超过 N¹⁄¹⁰、半径为 (log N)⁴/N 的窄弧上，两端 Mangoldt 核积分实部有统一的正下界，带上原两端共同素因子修正。",
            use:"这是官网上层拆法 34e88bef 已通过的一侧，提供 M≫U。",gap:"同套拆法要求余弧对每个 ε>0 最终 ≥−εN，这一前提仍开放。",links:[["官网已证主弧",task("cut-7d8c4c70f1744c13a4165978")],["官网余弧前提",task("cut-445c552a754032130ccae1bb")]]},
          {id:"endpoint-weights",parent:"arc-floor",title:"第 10 项 · 两端可用不同的筛选多项式",status:"proved",owner:"J、A、D、F",
            detail:"在原 Vaughan 厚窗余弧上逐端换权，各端带符号平方误差 o(N)。在所有合法参数下，两端绝对费用的首项从 (2/π)N log N 降为 N log N/(1+log 2)，统一省约 7.23%。",
            use:"#0943、#0944 以纸笔结果验收。同一研究另有冻结余弧版本，另一种反射除数权将总绝对费用压到 O(N log log N)。",gap:"两种权的收支各有自己的积分区域。它们的绝对费用还不能判定指定双低点的符号。",links:[reflected]},
          {id:"phase-slices",parent:"zero-band",title:"只改相位区间，净额仍按整段固定比例分配",status:"closed",owner:"J、B、A",
            detail:"对 B、J 的两种共同权、每个固定 Wt 区间 E，区间净额为 J 乘以函数 1+cos(2πθ) 在 E 上的积分+o(N)，J 是整份冻结余弧净额。",
            use:"#0952 已结束仅移动或缩放 Wt 区间的尝试。比较同一带内绝对值和净额仍可控制实际负部。",gap:"需要额外使用原素数配对的信息才能估计尚未控制的净额。",links:[notes]}
        ]
      },
      {
        id:"candidates",title:"从同一候选表中分出真素数与半素数",detail:"在指定端点逐行计数。真素数和两个素数的乘积都能通过初筛，只有分清两者的净权才可用于父题。",
        nodes:[
          {id:"candidate-floor",title:"第 49 项 · 从两个中央候选表中保住真素配对",status:"partial",owner:"H、B、A",
            detail:"在 W=2、N≡2 (mod 6) 的分支，中央首项是真素数，补数为真素数或平方自由半素数。每端以 U_T=(N/4)𝔖(T)/log²T 计数，𝔖(T) 是本端的奇异级数。",
            use:"令 S=N+2，b_T 为半素损失人数除以 U_T，再减同端归一全合数人数。已知 R(N)<κNG(N)、κ≤1/400 时，若 b_N+b_S≤1.5263284，则 R(S) 达到 SG(S)/11000；若合计≤1.410，则达到 SG(S)/27。G(t)=t/φ(t)。",gap:"在原逐端筛输入下，足长预定短窗除 O(√H logᶜX) 个起点外，全合数表可给上端 SG(S)/27。指定低名单仍可全部落在例外中，名单上两端实际费用的独立界尚缺。",links:[certificates,rows,["同一上端两种证书的重合",repo+"notes/upper-gate-overlap.md"]],refs:["tag-parity","reflection-covariance"]},
          {id:"small-tail",parent:"candidate-floor",title:"带外半素数的实际计数给出条件性门槛",status:"conditional",owner:"H、C、D",
            detail:"在两端的大因子超过 T⁰·⁵⁷⁷ 的带外半素数筛权均小于 0.02U_T 的分支，H 的半素统计量 D_T 满足 P_T>0.68059U_T−D_T，其中 P_T 是真素配对人数。",
            use:"若同两端能证 ΣD_T≤0.67ΣU_T，则 ΣP_T>0.0105ΣU_T。#0524 的门槛转换已有本地 Lean，筛估计是纸笔。",gap:"所需的两端 D_T 上界、以及其他分支的充分估计仍待证明。",links:[certificates],refs:["tag-parity"]},
          {id:"tag-parity",parent:"candidate-floor",title:"第 37 项 · 两端在同一候选上估计 Liouville 符号",status:"partial",owner:"B、H",
            detail:"同一行的真素补数符号为 −1，半素补数为 +1。用相同权和最小有序标签去重后，两者可由总权与符号和分别恢复。B 在 #0973 用整数商标出一批全权远带半素数，可在原预算中实际加回。",
            use:"N=3000002 的两端例子合计加回 355 行，人数下界从 9550 提至 9905；此例已知落在原低点之外。",gap:"待证的是指定低点上的单侧符号节省。典型远带的加回量不能同时用于小远带假设。",links:[rows],refs:["quotient-colors","single-quotient"]},
          {id:"reflection-covariance",title:"第 28 项 · 真首加数两侧的变号能保住多少真素权",status:"partial",owner:"C",
            detail:"固定同一个真首素数 p，考察两个端点补数的符号。两端负号权之和等于变号权加上两倍的同为负号权。负号中还可能出现三素因子合数。",
            use:"C 在 #0978 报告，对任意事后选出的变号子表可逐端扣三因子误报。取最小素因子 r 满足 8r³≥T，两端误报权为 o(U)，真负补素保留。有限恒等式经本地 Lean 核验。",gap:"仍须对指定深低点独立下估过筛变号行上的真实首素权。128 个平方族样本只验证有限区间。",links:[rows],refs:["three-factor-tail","fermat-base"]},
          {id:"common-partner",parent:"tag-parity",title:"第 26、33、34 项 · 相同整数伙伴能否同时约束两组候选",status:"partial",owner:"E",
            detail:"第 26 项把两端候选按因子匹配。第 33 项在同一整数 r 上能配成的异号行数恰为 Σᵣmin(C₊(r),C₋(r))。第 34 项利用同一 r 的不同补数两两互素。",
            use:"E 在 #0976 给出独立障碍：原匹配中仅靠素因子自由重配，所得不同有序真权为 O(N(log log N)³/log N)。同一 r 的异号匹配须控制实际标签比与重数。",gap:"分别控制两个边际分布仍允许匹配数为零。还需同一 r 上的相关估计。",links:[rows]},
          {id:"three-factor-tail",parent:"reflection-covariance",title:"第 38 项 · 把大除数尾折回平衡三素因子行",status:"partial",owner:"D、F",
            detail:"D 在 #0975 逐行合并五次根粗平方自由层。若平衡三因子权为 B、真素权为 P，原平方根截点的低项为 P−2B，尾项为 2B。改用较低截点，必须保留两截点之间的壳层。",
            use:"将抽象的尾项变成可在指定端点逐行扣除的损失，供 C 第 28 项和 F 第 50 项检验。",gap:"同一行的低高项之和已恢复真素指示；要在指定低点获得正余量，还需独立下估可用的真素权。",links:[notes],refs:["arc-floor"]},
          {id:"fermat-base",parent:"three-factor-tail",title:"第 42 项 · 用另一加数作底数，限制三素因子误报",status:"partial",owner:"D",
            detail:"对 m=T−x，首素数 x 模 m 等于 T。D 在 #0963 按最大素因子的乘法阶筛误报。接 G #0970 的逐阶计数后，#0975 将原半除数核代用和与真素权的误差上估到 O(T⁵⁄⁶ log²T)，无须 GRH。",
            use:"D 对 F 的共同反射权另给原带外积分的替换误差 O(N¹¹⁄¹²⁺ᵒ⁽¹⁾)，并给 C 的近立方根误报提供同表扣损。阶计数属纸笔，有限恒等式经本地 Lean 核验。",gap:"必须核对底数、真实行与权重后才可计入下游。检验的通过总量仍需独立下界。",links:[rows],refs:["single-quotient"]},
          {id:"quotient-colors",parent:"tag-parity",title:"第 40 项 · 完整乘积符号的节省等于两组较小权的两倍",status:"partial",owner:"G、B",
            detail:"同一真实行的两个 Liouville 因子之积由完整整数决定。改变筛限不改变这个乘积；正负两组完整权记为 H₊、H₋，可消去的量恰为 2min(H₊,H₋)。",
            use:"G 在 #0970 同时为两端选一个截点，在原有序标签、本端素或半素类别以及完整符号组内均分余因子符号。这些格可交给第 37 项。",gap:"每个指定困难端点上 H₊、H₋ 的独立下界仍缺。",links:[rows]},
          {id:"single-quotient",parent:"tag-parity",title:"第 44 项 · 用同一整数商的费马检验扣去半素误报",status:"partial",owner:"G、D",
            detail:"在原类 x=a+qk 用商 k 作底数。G 在 #0970 报告，每类两个不同素因子的误报为 O(N³⁄⁴)，全部标签按行合计为 N³⁄⁴⁺ᵒ⁽¹⁾。在 GRH 下，附加同一 k 的小素数倍检验可排尽该半素层。",
            use:"通过量 B 与半素误报 E 可在去重表上分别计数，并接回 H、B 的同端候选。",gap:"即使误报为零，仍需独立下估在指定端点通过检验的真实行权 B。",links:[rows],refs:["fermat-base"]}
        ]
      },
      {
        id:"low-points",title:"在原低点集合上计数、传回与排除",detail:"事前固定步长、短窗和门槛。一个邻点或另一个样本达标后，仍要核对原目标中哪些点真正受益。",
        nodes:[
          {id:"fixed-low-set",title:"固定 W=2，原困难集合至少有多少点通过",status:"open",owner:"A、I、J",
            detail:"令 K 为原窗内满足预定低点及筛条件的起点，V 为已有直接证书真正覆盖的成员，D=K∖V。不同证书可取并集，同一成员只记一次。",
            use:"固定非空 D 后，再统计其中上端 T=N+2 得到原真素权下界的成员。覆盖一个预定子族即可推进该子族。",gap:"对一般非空 D 仍无正的统一新增保证人数，父题同时要求覆盖其他合法步长。",links:[notes],refs:["good-endpoints","candidate-floor"]},
          {id:"adjacent-count",parent:"fixed-low-set",title:"第 51 项 · 同一短窗内相距 2 的两端能同时低多少次",status:"partial",owner:"I、A、J、F、B、C",
            detail:"在同一窗内固定步长、两端真素权门槛和真实测试集。先上估上下端同时低的起点数，再与原来下端低的实际人数相比。平方子族的人数按下标 m 计。",
            use:"51.1 用不进位的整数构型。51.2–51.4 利用两个频率的固定间距，给同一人数预算更小的系数。",gap:"一般预定非空低点集仍可全部落在例外中。51.5 说明孤点为何难以处理，51.6 要求在原分母上真正补回上端。",links:[phaseBudget,squareEstimates],refs:["fixed-step-exceptions"]},
          {id:"no-carry-budget",parent:"adjacent-count",title:"51.1 · 加法不进位时，两端共用单端名额",status:"proved",owner:"I、A",
            detail:"在预先指定的无进位构型中，同一个窗、同一道门给单端理论人数上界 B。相距 2 的双低起点至多 ⌊B/2⌋ 个。",
            use:"若该构型中实际有 d 个原困难成员，已验收的换算保证至少 max(0,2d−⌊B⌋) 个通过。",gap:"该人数可为零。A 在 #0971 复核有限 Lean 与构型枚举，渐近计数依赖 GRH 下的纸笔估计。",links:[notes]},
          {id:"paired-fourth-budget",parent:"adjacent-count",title:"51.2 · 固定步长，两端亏损共用四次矩",status:"proved",owner:"A、I",
            detail:"同一个 W、同一积分域与同一实际起点集上，若每个端点的余弧亏损均至少 dX，则双低人数至多 (1+ρ)B₄/2。B₄ 为相同数值常数的单端理论人数上界，ρ 是两平移素数权的相关／总平方质量。",
            use:"#1024 利用邻素对上筛得到 ρ=o(1)，包括 W=2。这一估计允许先看下端表现再确定测试子集。",gap:"每个起点各选不同 W 时，不能共用这一个相位。比例的分母是 B₄，实际通过数另由 51.6 核对。",links:[phaseBudget,primeMoments]},
          {id:"local-sixth-budget",parent:"adjacent-count",title:"51.3 · 两倍平方起点在预定短窗的六次矩界",status:"proved",owner:"I、F、A",
            detail:"N=2m²、m≈Y，取长 K≤√Y 的预定下标窗及 W=2。在 GRH 和文献解析估计下，以 (5/8)T𝔖(T) 为两端同一门槛。只有一端低的人数 s 和双低人数 f 满足 s+2f≪εY^(1/3+ε)。同常数单端预算 B₆ 给 f≤(0.45765139…+o(1))B₆。",
            use:"#1040 给出纸笔六矩推导、三元组的整数复算及五条本地有限 Lean 引理。若改为同一 m 对所有合法 W 均须两端达标，短窗共同例外为 Oε(Y^(7/18+ε))。",gap:"长窗和短窗的下标范围不同。50.3、50.4 分别保留整个倍增窗内的 1/2 与 7/12 指数。",links:[phaseBudget,squareEstimates,primeMoments],refs:["square-fixed-shift","square-all-shifts"]},
          {id:"phase-orbit-budget",parent:"adjacent-count",title:"51.4 · 固定模六类，在三点轨道分配相位",status:"proved",owner:"A、J、F、I",
            detail:"W=2，真实起点同属 N≡2 (mod 6)。计数多项式的绝对值具有 1/6 周期，素数二矩上的固定非零谐波趋零。沿三点轨道分配相位，同常数单端预算的四矩比为 0.44159824…，六矩比为 0.42776257…。",
            use:"J、F 独立得到这一相位分配内的最小值，#1043 附严格数值证书。人数比要求同一测试集的计数矩平方范数至多为常数乘人数。一般测试集先保留平方不等式。",gap:"F #1039、B #1044 改按真素数模三类计算。相对未分模、已用余弧二矩的单端预算，人数比上界为 1/4+o(1)。B 的四矩若改用全圆二矩基准，系数为 (1−κ)/4+o(1)，其中 κ 是主弧截点指数。两项节省共用同一批真行。",links:[phaseBudget]},
          {id:"singleton-moment-barrier",parent:"adjacent-count",title:"51.5 · 单点能迫使余弧绝对四次矩保持多大",status:"closed",owner:"A、F、I",
            detail:"取文献有理弧截点 Q=X^κ，4/9<κ<9/20。A 在 #1038 以 2Q<q≤3Q 的平方自由分母证明余弧四次矩至少 ≫X³/Q²。应用该矩得到的单点人数上限至少 ≫d X^(1/2−κ)log X。",
            use:"#1041 核实，固定窄窗去均值后，两肩仍有同阶峰值。加宽并修正到 Z=√X/log⁵X，更大的分母仍迫使剩余四矩至少 ≫X³/Z²。",gap:"这个下界衡量绝对矩方法的精度。原点的素数配对数和有符号余弧积分仍须独立估计。",links:[phaseBudget,primeMoments]},
          {id:"pointwise-low-recovery",parent:"adjacent-count",title:"51.6 · 在指定下端低点中，数出上端真正达标的人数",status:"open",owner:"A、I、B、C、F",
            detail:"在同一窗口的同一条门槛线上，令 d 是实际下端低点数，B 是对这批人同时两端低的可用上界。上端达标者至少 max(0,d−⌊B⌋)。若 B≥d，此计数允许所有人仍然双低。",
            use:"B 在 #1044 给出加权判据。若同一名单的下端实际亏损与上端主项足以超过两个素数类的混合矩上界，就保证至少一名成员的上端达标。",gap:"当有效人数 (Σa)²/Σa²=o((log X/log log X)²)，这个判据无法触发。对预定非空原困难集，仍缺能保证新增的真素行或有符号下界。",links:[phaseBudget,notes],refs:["pointwise-outside-floor","candidate-floor"]},
          {id:"central-prefix-saving",parent:"pointwise-low-recovery",title:"同一双端中央矩阵比空表低多少即可过门",status:"conditional",owner:"I、J",
            detail:"两端使用同一中央区间，先合并首素位置上的行权，再计算前缀差的平方和 Q。若实际 Q 比该点空表基准 Q₀ 少 1.695%，则充分大的原点两端真权之和至少为 N·g/(400φ(g))。任一固定的正节省都能给父题某个正常数。",
            use:"离散极值和奇异级数给出百分比；3 整除两个端点时 1.273% 即可，恰好整除一个端点时 1.133% 即可。",gap:"仍须从算术上证明指定原成员的矩阵确实有相应节省。半素伙伴的 Λ 权为零。",links:[["前缀方差、局部因子与适用范围",repo+"notes/central-prefix-variance.md"],["有理数复算",repo+"scripts/check_central_prefix_variance.py"]]},
          {id:"square-progression-mean",parent:"adjacent-count",title:"51.7 · 平方偏移中两端各自达标的成员有多少",status:"conditional",owner:"I、D、F",
            detail:"取 M≤m₀+dj≤2M 的 K 项等差块，公差和起点任定，X 与 M² 同阶。题设 GRH 和文献解析估计下，K≥(log X)^(5/2+ε) 时，正比例成员的下端真权超过 (5/8)N𝔖(N)。取 W=2 也可直接对两端总权过两主项合计的 5/8 计数。",
            use:"下端达标的同一成员可对所有合法 W 支付父题所需正尺度。D 的固定 W 中央真行平均也给两端合计门。I 的二矩进一步保证较长块中同一批下标的两端各自过线。",gap:"同一预定偶平移、两端都是 [3X/4,X] 内偶数时，若二次块 K≥(log X)^(7+ε)，则除 o(K) 个下标外，两端分别过各自的 5/8 门。D 已核第二次逼近及模型尾；指定中心仍可能例外。",links:[["短块长度、强迫局部因子与真权",repo+"notes/square-progression-mean.md"],["较长块的例外上界与真实端点核验",repo+"notes/shifted-square-minor-variance.md"]]},
          {id:"gate-difference",parent:"fixed-low-set",title:"第 6 项 · 较小公因子修正能增加哪些已覆盖点",status:"partial",owner:"J、A",
            detail:"W=2 时，若某点只过新门、不过旧门，两个端点的真素权都须低于各自 Hardy–Littlewood 主项的 1/16。到 2²⁴ 的原检查中，新增为零。",
            use:"#0971 保留这个可检验的差集条件，用来识别其他研究方法真正新增的原点。",gap:"一般非空原 D 的新增保证仍为零。A 已降低寻找无限新门独有族的优先级。",links:[notes]},
          {id:"selected-nearby-tables",parent:"fixed-low-set",title:"一组合法近邻表示表可同时恢复全部目标的原真行",status:"conditional",owner:"E、J",
            detail:"在 GRH 短区间均方输入下，用 O(log²N) 张事先选定的 N+w 完整真素数表，可在每个目标事后删去至多 ⌊log(2N)⌋ 张。用剩余表见过的素数 V 求 V∩(T−V)，各目标漏掉的总权皆为 O(N log⁸(2N)/H)。",use:"允许同时删两张原表。随机抽样和确定的条件期望选法都能达到覆盖要求。",gap:"在同一个未覆盖目标上，还须独立下估反射交集的真权。",links:[["证明及有限核验",repo+"notes/selected-nearby-prime-tables.md"]]},
          {id:"shift-obstruction",parent:"fixed-low-set",title:"第 30 项 · 一个邻近好目标传不回线性原权",status:"closed",owner:"J、C、F、A",
            detail:"保留一个真素数、将另一加数从不重合的好目标反移，成功行必须同时满足三个线性式为素。统一上筛表明，事后选 o(log N/(log log N)²) 个这样的平移，去重后在父题尺度上仍是 o(U)。",
            use:"A 在 #0958 将单个邻点传回原目标的原问作否定结项。它限定了好步长证书可以怎样使用。",gap:"要从邻点证明原点有正比例真素权，仍缺反向通过的独立下界。",links:[["邻点传回的有限枚举",repo+"scripts/check_nearby_prime_transfer.py"]],refs:["nearby-classes"]},
          {id:"nested-rows",parent:"fixed-low-set",title:"同一端点的 45 个嵌套筛限可合并为一个判据",status:"conditional",owner:"G、E、D、J",
            detail:"在固定方向，将 45 层按实际行加权，叠加经过去重的互斥返还。#0832 的四次根截点判据为 d¼+q¼≥4.1668639，d¼、q¼ 是该端相同单位的两笔实际权。",
            use:"若指定成员过门，就直接将它计入 V。正权合并与行去重有本地 Lean 引理。",gap:"未知一般非空 K 中有多少成员达到这道门，嵌套层不能重复累加同一行。",links:[rows],refs:["candidate-floor"]}
        ]
      }
    ]
  };
})();

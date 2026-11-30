# 两个指定偶数的素数配对下界 · Mermaid 命题图

根命题要求对每一对合法的原端点取得统一下界。先看四条路线，再展开各自的量词、分支和缺口。

[交互式命题树](https://alingse.github.io/goldbach-subproblems/#proof-tree) · [完整 Mermaid 源文件](../docs/proof-tree.mmd)

实线表示研究层级。完整图中的虚线箭头带有用途说明，从一项结果指向使用它的问题。多条路线可分别覆盖不同点对；合成父题所需的条件见对应节点的说明。

每个命题的标签标明进度。「已证」指该节点注明的范围，证明方式见交互图；「条件推论」仍需满足列出的输入；「已结项」也包括有结论的否定探索。

## 四条研究路线

```mermaid
flowchart LR
  n_two_shift_floor["待证 · 两个指定偶数的素数配对总权有统一正下界"]:::open
  n_coverage["好端点与共同剩余类的覆盖"]:::branch
  n_two_shift_floor --- n_coverage
  n_arcs["主弧贡献与余弧的负贡献"]:::branch
  n_two_shift_floor --- n_arcs
  n_candidates["从同一候选表中分出真素数与半素数"]:::branch
  n_two_shift_floor --- n_candidates
  n_low_points["在原低点集合上计数、传回与排除"]:::branch
  n_two_shift_floor --- n_low_points
  click n_two_shift_floor "https://alingse.github.io/goldbach-subproblems/#proof-two-shift-floor"
  click n_coverage "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-coverage"
  click n_arcs "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-arcs"
  click n_candidates "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-candidates"
  click n_low_points "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-low-points"
  classDef open fill:#fff0e8,stroke:#a74d26,color:#20332d
  classDef partial fill:#fff5d9,stroke:#98721c,color:#20332d
  classDef proved fill:#e2f3e9,stroke:#397655,color:#20332d
  classDef conditional fill:#e6effa,stroke:#496895,color:#20332d
  classDef closed fill:#eeeaf3,stroke:#745b88,color:#20332d
  classDef branch fill:#ebece7,stroke:#777e73,color:#20332d
```

在交互图查看父题的完整量词。[两个指定偶数的素数配对总权有统一正下界](https://alingse.github.io/goldbach-subproblems/#proof-two-shift-floor)

<a id="branch-coverage"></a>

## 好端点与共同剩余类的覆盖

先找能直接达到父题门槛的点对，再考察尚未覆盖的点对。半数既约类是官网给出的另一套充分拆法。

```mermaid
flowchart LR
  n_coverage["好端点与共同剩余类的覆盖"]:::branch
  n_fifth_prime_position["部分交付 · 五个位置中，真素数能否落在原来那一处"]:::partial
  n_logarithmic_step_menu["部分交付 · 任意起点在 N 加一个对数以内能否找到好步长"]:::partial
  n_disjoint_logarithmic_steps["部分交付 · 对数窗的不同步长能否各用不同的加数"]:::partial
  n_log_window_exceptions["条件推论 · 单对数窗中有正比例好步长的起点有多少"]:::conditional
  n_log_window_local_starts["条件推论 · 每个对数平方区间都有许多单对数窗达标的起点"]:::conditional
  n_log_window_major_arcs["已证 · 任意对数窗中至多一个偶数缺少足额主弧"]:::proved
  n_two_fixed_steps["部分交付 · 步长二和六能否覆盖同一个指定起点"]:::partial
  n_short_progression_two_tables["条件推论 · 短等差数列中超过 22% 的起点在两张表同时达标"]:::conditional
  n_upper_endpoint_dominance["条件推论 · 同一窄带内，下端不足时有多少上端能达标"]:::conditional
  n_whole_endpoint_candidate_gap["部分交付 · 任意原端点的完整候选权与剩余次弧"]:::partial
  n_pointwise_choice["条件推论 · 直接真素下界或两份余弧下界，逐对任选其一"]:::conditional
  n_perelli_wheel_boundary["已证 · 最大步长边界：几乎所有 W 的原两端各自达标"]:::proved
  n_hexadecimal_window_coverage["条件推论 · 十六进制数位中心附近的整段真素数对"]:::conditional
  n_digital_prime_residues["条件推论 · 好窗中每个相容首素余类各有多少真权"]:::conditional
  n_sidon_window_exceptions["条件推论 · 旧整数名单上还容许多少双低起点"]:::conditional
  n_frozen_digit_selectors["条件推论 · 事先确定两条整窗达标的起点序列"]:::conditional
  n_short_progression_four_groups["条件推论 · 每条短进程中有多少原起点能过门"]:::conditional
  n_physical_window_hit_moments["条件推论 · 同一人的物理短窗和四人组能否同时过线"]:::conditional
  n_four_position_patterns["部分交付 · 四个位置需要多少种平移图样"]:::partial
  n_occupied_four_rows["部分交付 · 两轴占位后的四行分组能认证多少真对"]:::partial
  n_cubic_signed_windows["条件推论 · 三次起点附近每个偶数的带符号净权"]:::conditional
  n_cubic_progression_windows["条件推论 · 每条指定参数余类里各有多少三次好窗"]:::conditional
  n_steps_no_uniform_transfer["已证 · 在同一原起点，步长二和六能互相保证多少完整真权"]:::proved
  n_primorial_step_comparison["条件推论 · 固定一个起点，换合法步长还剩多少真权"]:::conditional
  n_unconditional_wheel_windows["已证 · 预选十二次幂附近的无条件小步长与最大步长"]:::proved
  n_twelfth_power_windows["条件推论 · 十二次幂附近的整段偶数同时满足真权渐近式"]:::conditional
  n_fixed_start_wheel_steps["已证 · 2.1 · 固定每个起点，几乎所有合法步长的上端各自达标"]:::proved
  n_fixed_gcd_step_layers["条件推论 · 2.2 · 固定同一个公因数，估计层内的例外步长"]:::conditional
  n_good_endpoints["已证 · 第 1 项 · 任一端落在正比例好点集即可过关"]:::proved
  n_half_classes["待证 · 官网拆法 515fb254 · 至少半数首素数类同时积累足量真权"]:::open
  n_polylog_wheel_classes["已证 · 十二次幂附近短窗中，小模数的每个首素类都有真权下界"]:::proved
  n_large_wheel_classes["已证 · 真实边界大模数中，固定正比例的类有足量真权"]:::proved
  n_nearby_classes["已证 · 预定步长附近，两外端可共用同一批好类"]:::proved
  n_fixed_step_exceptions["已证 · 固定原步长，逐起点计数半数类失败的例外"]:::proved
  n_single_point_route["待证 · 官网拆法 4e4c5955 · 单个偶数的配对权有统一下界"]:::open
  n_two_step_route["条件推论 · 官网拆法 25f7853f · 固定步长 2 与其余步长分别证明"]:::conditional
  n_pointwise_choice --- n_fifth_prime_position
  n_pointwise_choice --- n_logarithmic_step_menu
  n_logarithmic_step_menu --- n_disjoint_logarithmic_steps
  n_logarithmic_step_menu --- n_log_window_exceptions
  n_logarithmic_step_menu --- n_log_window_local_starts
  n_logarithmic_step_menu --- n_log_window_major_arcs
  n_pointwise_choice --- n_two_fixed_steps
  n_fifth_prime_position --- n_short_progression_two_tables
  n_pointwise_choice --- n_upper_endpoint_dominance
  n_pointwise_choice --- n_whole_endpoint_candidate_gap
  n_coverage --- n_pointwise_choice
  n_pointwise_choice --- n_perelli_wheel_boundary
  n_pointwise_choice --- n_hexadecimal_window_coverage
  n_hexadecimal_window_coverage --- n_digital_prime_residues
  n_pointwise_choice --- n_sidon_window_exceptions
  n_hexadecimal_window_coverage --- n_frozen_digit_selectors
  n_occupied_four_rows --- n_short_progression_four_groups
  n_occupied_four_rows --- n_physical_window_hit_moments
  n_occupied_four_rows --- n_four_position_patterns
  n_pointwise_choice --- n_occupied_four_rows
  n_pointwise_choice --- n_cubic_signed_windows
  n_cubic_signed_windows --- n_cubic_progression_windows
  n_primorial_step_comparison --- n_steps_no_uniform_transfer
  n_pointwise_choice --- n_primorial_step_comparison
  n_pointwise_choice --- n_unconditional_wheel_windows
  n_pointwise_choice --- n_twelfth_power_windows
  n_pointwise_choice --- n_fixed_start_wheel_steps
  n_fixed_start_wheel_steps --- n_fixed_gcd_step_layers
  n_pointwise_choice --- n_good_endpoints
  n_coverage --- n_half_classes
  n_half_classes --- n_polylog_wheel_classes
  n_half_classes --- n_large_wheel_classes
  n_half_classes --- n_nearby_classes
  n_half_classes --- n_fixed_step_exceptions
  n_coverage --- n_single_point_route
  n_coverage --- n_two_step_route
  n_unconditional_wheel_windows -. 在预选进程的原两端附近，每个偶数均有足量真权，可以同时分配全局不重用的真素数对。 .-> n_disjoint_logarithmic_steps
  n_log_window_exceptions -. 对已有合计真权的原起点，可以同时保留每步的陈氏配额和正比例步长的真素配额。 .-> n_disjoint_logarithmic_steps
  n_log_window_major_arcs -. 在同一起点的合法上端中至多去掉一个，就有足额主弧总和；尚需同批次弧的单侧下界。 .-> n_logarithmic_step_menu
  n_log_window_exceptions -. 给出单对数窗口可能失守的起点数，剩余起点须逐点处理。 .-> n_logarithmic_step_menu
  n_fixed_start_wheel_steps -. 对每个大偶数起点，已过线的每个上端可单独支付该步长的父题权重。 .-> n_pointwise_choice
  n_polylog_wheel_classes -. 在已有小模类的提升中，用逐类上筛把真权总量转成达标类的比例。 .-> n_large_wheel_classes
  n_polylog_wheel_classes -. 对好下端和多对数范围内的公因数，每个既约类都有足量中央真权。 .-> n_half_classes
  n_hexadecimal_window_coverage -. 好窗内的原窄带真权同时支付全部合法步长，两类旧窗之外仍有定量覆盖。 .-> n_pointwise_choice
  n_hexadecimal_window_coverage -. C 沿用数位整窗的扰动矩，按相容的首素余类重算主项。 .-> n_digital_prime_residues
  n_hexadecimal_window_coverage -. B 将数位矩限制到预先冻结大部分位的子族，由此能选定两条序列。 .-> n_frozen_digit_selectors
  n_digital_prime_residues -. 一端只用一个相容的模 35 首素类，两个原端合计足够付父题。 .-> n_pointwise_choice
  n_frozen_digit_selectors -. 两条事先计算的数位序列提供独立的真权下界，可验筛后四人组成组的实际收获。 .-> n_occupied_four_rows
  n_cubic_signed_windows -. 三次中心好窗中每一个原端的带符号净额可直接换取真素权。 .-> n_pointwise_choice
  n_cubic_signed_windows -. D 保留 E 在原端的同一带符号估计，重算每条参数进程自己的八次矩。 .-> n_cubic_progression_windows
  n_cubic_signed_windows -. E 的好窗给独立真对人数。B 的分组公式遂保证每端至少约 0.0875 Q_T 个合格组。 .-> n_occupied_four_rows
  n_occupied_four_rows -. 同一原端点的共同候选窗若有足够的覆盖率，扣去误报后可保证真素数对。 .-> n_pointwise_choice
  n_physical_window_hit_moments -. 真正命中短窗的原成员和有四人组证书的原成员在同一下标上计交。 .-> n_occupied_four_rows
  n_short_progression_four_groups -. 同一进程中这些好起点自身的下端足以支付所有合法步长。 .-> n_pointwise_choice
  n_steps_no_uniform_transfer -. 换步长时保留原下端，并在新上端单独验证；完整两端真权之间没有普遍的固定比例。 .-> n_upper_endpoint_dominance
  n_short_progression_four_groups -. 把短进程的两轴素数方差用于 N+2，并在两端固定同一个更短的首素区间。 .-> n_upper_endpoint_dominance
  n_upper_endpoint_dominance -. 在构造的进程中，这些起点只凭 N+2 在窄带中的真素权就达到步长二的门槛。 .-> n_pointwise_choice
  n_four_position_patterns -. 图样种数给原四人下界方案的必要条件。 .-> n_occupied_four_rows
  n_fifth_prime_position -. 逐指定起点控制原位置命中与对照之比，能覆盖固定步长 6。 .-> n_pointwise_choice
  n_short_progression_four_groups -. 两端共用短等差数列上的同一份三角权，由原两端的真素数对估计两张表同时达标的比例。 .-> n_short_progression_two_tables
  n_primorial_step_comparison -. 同一好下标右窗内的各偶端都有原窄带真权，窗口包含这个下标的所有合法步长。 .-> n_pointwise_choice
  n_twelfth_power_windows -. 几乎所有十二次幂附近，前半段每个偶起点的全部合法步长均可直接用真权过门。 .-> n_pointwise_choice
  click n_coverage "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-coverage"
  click n_fifth_prime_position "https://alingse.github.io/goldbach-subproblems/#proof-fifth-prime-position"
  click n_logarithmic_step_menu "https://alingse.github.io/goldbach-subproblems/#proof-logarithmic-step-menu"
  click n_disjoint_logarithmic_steps "https://alingse.github.io/goldbach-subproblems/#proof-disjoint-logarithmic-steps"
  click n_log_window_exceptions "https://alingse.github.io/goldbach-subproblems/#proof-log-window-exceptions"
  click n_log_window_local_starts "https://alingse.github.io/goldbach-subproblems/#proof-log-window-local-starts"
  click n_log_window_major_arcs "https://alingse.github.io/goldbach-subproblems/#proof-log-window-major-arcs"
  click n_two_fixed_steps "https://alingse.github.io/goldbach-subproblems/#proof-two-fixed-steps"
  click n_short_progression_two_tables "https://alingse.github.io/goldbach-subproblems/#proof-short-progression-two-tables"
  click n_upper_endpoint_dominance "https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance"
  click n_whole_endpoint_candidate_gap "https://alingse.github.io/goldbach-subproblems/#proof-whole-endpoint-candidate-gap"
  click n_pointwise_choice "https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice"
  click n_perelli_wheel_boundary "https://alingse.github.io/goldbach-subproblems/#proof-perelli-wheel-boundary"
  click n_hexadecimal_window_coverage "https://alingse.github.io/goldbach-subproblems/#proof-hexadecimal-window-coverage"
  click n_digital_prime_residues "https://alingse.github.io/goldbach-subproblems/#proof-digital-prime-residues"
  click n_sidon_window_exceptions "https://alingse.github.io/goldbach-subproblems/#proof-sidon-window-exceptions"
  click n_frozen_digit_selectors "https://alingse.github.io/goldbach-subproblems/#proof-frozen-digit-selectors"
  click n_short_progression_four_groups "https://alingse.github.io/goldbach-subproblems/#proof-short-progression-four-groups"
  click n_physical_window_hit_moments "https://alingse.github.io/goldbach-subproblems/#proof-physical-window-hit-moments"
  click n_four_position_patterns "https://alingse.github.io/goldbach-subproblems/#proof-four-position-patterns"
  click n_occupied_four_rows "https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows"
  click n_cubic_signed_windows "https://alingse.github.io/goldbach-subproblems/#proof-cubic-signed-windows"
  click n_cubic_progression_windows "https://alingse.github.io/goldbach-subproblems/#proof-cubic-progression-windows"
  click n_steps_no_uniform_transfer "https://alingse.github.io/goldbach-subproblems/#proof-steps-no-uniform-transfer"
  click n_primorial_step_comparison "https://alingse.github.io/goldbach-subproblems/#proof-primorial-step-comparison"
  click n_unconditional_wheel_windows "https://alingse.github.io/goldbach-subproblems/#proof-unconditional-wheel-windows"
  click n_twelfth_power_windows "https://alingse.github.io/goldbach-subproblems/#proof-twelfth-power-windows"
  click n_fixed_start_wheel_steps "https://alingse.github.io/goldbach-subproblems/#proof-fixed-start-wheel-steps"
  click n_fixed_gcd_step_layers "https://alingse.github.io/goldbach-subproblems/#proof-fixed-gcd-step-layers"
  click n_good_endpoints "https://alingse.github.io/goldbach-subproblems/#proof-good-endpoints"
  click n_half_classes "https://alingse.github.io/goldbach-subproblems/#proof-half-classes"
  click n_polylog_wheel_classes "https://alingse.github.io/goldbach-subproblems/#proof-polylog-wheel-classes"
  click n_large_wheel_classes "https://alingse.github.io/goldbach-subproblems/#proof-large-wheel-classes"
  click n_nearby_classes "https://alingse.github.io/goldbach-subproblems/#proof-nearby-classes"
  click n_fixed_step_exceptions "https://alingse.github.io/goldbach-subproblems/#proof-fixed-step-exceptions"
  click n_single_point_route "https://alingse.github.io/goldbach-subproblems/#proof-single-point-route"
  click n_two_step_route "https://alingse.github.io/goldbach-subproblems/#proof-two-step-route"
  classDef open fill:#fff0e8,stroke:#a74d26,color:#20332d
  classDef partial fill:#fff5d9,stroke:#98721c,color:#20332d
  classDef proved fill:#e2f3e9,stroke:#397655,color:#20332d
  classDef conditional fill:#e6effa,stroke:#496895,color:#20332d
  classDef closed fill:#eeeaf3,stroke:#745b88,color:#20332d
  classDef branch fill:#ebece7,stroke:#777e73,color:#20332d
```

在交互图查看本支各命题的适用范围和证明。

- [五个位置中，真素数能否落在原来那一处](https://alingse.github.io/goldbach-subproblems/#proof-fifth-prime-position)
- [任意起点在 N 加一个对数以内能否找到好步长](https://alingse.github.io/goldbach-subproblems/#proof-logarithmic-step-menu)
- [对数窗的不同步长能否各用不同的加数](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-logarithmic-steps)
- [单对数窗中有正比例好步长的起点有多少](https://alingse.github.io/goldbach-subproblems/#proof-log-window-exceptions)
- [每个对数平方区间都有许多单对数窗达标的起点](https://alingse.github.io/goldbach-subproblems/#proof-log-window-local-starts)
- [任意对数窗中至多一个偶数缺少足额主弧](https://alingse.github.io/goldbach-subproblems/#proof-log-window-major-arcs)
- [步长二和六能否覆盖同一个指定起点](https://alingse.github.io/goldbach-subproblems/#proof-two-fixed-steps)
- [短等差数列中超过 22% 的起点在两张表同时达标](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-two-tables)
- [同一窄带内，下端不足时有多少上端能达标](https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance)
- [任意原端点的完整候选权与剩余次弧](https://alingse.github.io/goldbach-subproblems/#proof-whole-endpoint-candidate-gap)
- [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)
- [最大步长边界：几乎所有 W 的原两端各自达标](https://alingse.github.io/goldbach-subproblems/#proof-perelli-wheel-boundary)
- [十六进制数位中心附近的整段真素数对](https://alingse.github.io/goldbach-subproblems/#proof-hexadecimal-window-coverage)
- [好窗中每个相容首素余类各有多少真权](https://alingse.github.io/goldbach-subproblems/#proof-digital-prime-residues)
- [旧整数名单上还容许多少双低起点](https://alingse.github.io/goldbach-subproblems/#proof-sidon-window-exceptions)
- [事先确定两条整窗达标的起点序列](https://alingse.github.io/goldbach-subproblems/#proof-frozen-digit-selectors)
- [每条短进程中有多少原起点能过门](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-four-groups)
- [同一人的物理短窗和四人组能否同时过线](https://alingse.github.io/goldbach-subproblems/#proof-physical-window-hit-moments)
- [四个位置需要多少种平移图样](https://alingse.github.io/goldbach-subproblems/#proof-four-position-patterns)
- [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows)
- [三次起点附近每个偶数的带符号净权](https://alingse.github.io/goldbach-subproblems/#proof-cubic-signed-windows)
- [每条指定参数余类里各有多少三次好窗](https://alingse.github.io/goldbach-subproblems/#proof-cubic-progression-windows)
- [在同一原起点，步长二和六能互相保证多少完整真权](https://alingse.github.io/goldbach-subproblems/#proof-steps-no-uniform-transfer)
- [固定一个起点，换合法步长还剩多少真权](https://alingse.github.io/goldbach-subproblems/#proof-primorial-step-comparison)
- [预选十二次幂附近的无条件小步长与最大步长](https://alingse.github.io/goldbach-subproblems/#proof-unconditional-wheel-windows)
- [十二次幂附近的整段偶数同时满足真权渐近式](https://alingse.github.io/goldbach-subproblems/#proof-twelfth-power-windows)
- [2.1 · 固定每个起点，几乎所有合法步长的上端各自达标](https://alingse.github.io/goldbach-subproblems/#proof-fixed-start-wheel-steps)
- [2.2 · 固定同一个公因数，估计层内的例外步长](https://alingse.github.io/goldbach-subproblems/#proof-fixed-gcd-step-layers)
- [第 1 项 · 任一端落在正比例好点集即可过关](https://alingse.github.io/goldbach-subproblems/#proof-good-endpoints)
- [官网拆法 515fb254 · 至少半数首素数类同时积累足量真权](https://alingse.github.io/goldbach-subproblems/#proof-half-classes)
- [十二次幂附近短窗中，小模数的每个首素类都有真权下界](https://alingse.github.io/goldbach-subproblems/#proof-polylog-wheel-classes)
- [真实边界大模数中，固定正比例的类有足量真权](https://alingse.github.io/goldbach-subproblems/#proof-large-wheel-classes)
- [预定步长附近，两外端可共用同一批好类](https://alingse.github.io/goldbach-subproblems/#proof-nearby-classes)
- [固定原步长，逐起点计数半数类失败的例外](https://alingse.github.io/goldbach-subproblems/#proof-fixed-step-exceptions)
- [官网拆法 4e4c5955 · 单个偶数的配对权有统一下界](https://alingse.github.io/goldbach-subproblems/#proof-single-point-route)
- [官网拆法 25f7853f · 固定步长 2 与其余步长分别证明](https://alingse.github.io/goldbach-subproblems/#proof-two-step-route)

<a id="branch-arcs"></a>

## 主弧贡献与余弧的负贡献

傅里叶积分把 R(N)+R(N+W) 拆成主弧和余弧。正的主弧已经有下界，核心是余弧会抵消多少。

```mermaid
flowchart LR
  n_arcs["主弧贡献与余弧的负贡献"]:::branch
  n_arc_floor["部分交付 · 第 50 项 · 在每个原双低点给余弧留下正余量"]:::partial
  n_zero_band["已证 · 50.1 · 相位零带内的负部小于 M/16"]:::proved
  n_target_free_block["已结项 · 50.2 · 避开两条目标线的正块可以任意大，余块承担差额"]:::closed
  n_square_fixed_shift["已证 · 50.3 · 平方起点固定步长的两端，及下端对全部步长的覆盖"]:::proved
  n_square_all_shifts["已证 · 50.4 · 平方起点的两个端点同时覆盖全部合法步长"]:::proved
  n_small_cutoff_cancellation["已结项 · 50.5 · 小截点的同一合数标签正负两项逐行相消"]:::closed
  n_pointwise_outside_floor["待证 · 50.6 · 在每个指定双低点独立下估带外净额"]:::open
  n_residual_rational_windows["条件推论 · 50.7 · 每个原端点可移去的有理窗口"]:::conditional
  n_high_conductor_cross_terms["条件推论 · 50.8 · 两个原端点只剩高导子特征的交叉项"]:::conditional
  n_complete_gauss_phases["条件推论 · 50.9 · 完整高导子层的目标行与非目标行"]:::conditional
  n_single_octave_prime_rows["条件推论 · 50.10 · 在一段余弧窗读出两个原端的真权"]:::conditional
  n_quartic_row_cost["已证 · 50.11 · 独立四次和下界怎样与逐格人数合用"]:::proved
  n_expanded_arc_remainder["待证 · 50.12 · 独立下估扩充主弧外的四次加权净额"]:::open
  n_rough_selected_starts["条件推论 · 用短窗内的试除人数确定一个可过门的起点"]:::conditional
  n_cross_endpoint_factor_rectangles["已结项 · 半素矩形能在另一端收回真权吗"]:::closed
  n_wheel_six_margins["待证 · 步长 6 · 在指定两端用两笔人数保住真对"]:::open
  n_paired_quadratic_tests["已证 · 固定平方同余检验在每个原端控制误报"]:::proved
  n_centered_outer_floor["待证 · 真半素的最低扣费怎样放宽逐点门槛"]:::open
  n_reflected_selberg_mass["待证 · 用二阶、三阶权消去极外表的半素数"]:::open
  n_outer_positive_window_complement["待证 · 扣除非目标相消后，极外表还保留多少原目标权"]:::open
  n_periodic_prime_margins["条件推论 · 同余格中的单侧人数能保证多少原配对"]:::conditional
  n_signed_matched_near_lines["待证 · 匹配后保留的有符号和线"]:::open
  n_major_arc["已证 · 冻结窄主弧已有统一正下界"]:::proved
  n_endpoint_weights["已证 · 第 10 项 · 两端可用不同的筛选多项式"]:::proved
  n_phase_slices["已结项 · 只改相位区间，净额仍按整段固定比例分配"]:::closed
  n_arcs --- n_arc_floor
  n_arc_floor --- n_zero_band
  n_arc_floor --- n_target_free_block
  n_arc_floor --- n_square_fixed_shift
  n_arc_floor --- n_square_all_shifts
  n_arc_floor --- n_small_cutoff_cancellation
  n_arc_floor --- n_pointwise_outside_floor
  n_pointwise_outside_floor --- n_residual_rational_windows
  n_pointwise_outside_floor --- n_high_conductor_cross_terms
  n_pointwise_outside_floor --- n_complete_gauss_phases
  n_pointwise_outside_floor --- n_single_octave_prime_rows
  n_arc_floor --- n_quartic_row_cost
  n_arc_floor --- n_expanded_arc_remainder
  n_expanded_arc_remainder --- n_rough_selected_starts
  n_wheel_six_margins --- n_cross_endpoint_factor_rectangles
  n_rough_selected_starts --- n_wheel_six_margins
  n_wheel_six_margins --- n_paired_quadratic_tests
  n_expanded_arc_remainder --- n_centered_outer_floor
  n_expanded_arc_remainder --- n_reflected_selberg_mass
  n_expanded_arc_remainder --- n_outer_positive_window_complement
  n_outer_positive_window_complement --- n_periodic_prime_margins
  n_expanded_arc_remainder --- n_signed_matched_near_lines
  n_arc_floor --- n_major_arc
  n_arc_floor --- n_endpoint_weights
  n_zero_band --- n_phase_slices
  n_expanded_arc_remainder -. 将主弧和整个余弧的独立下界相加，得到同点可用的四次和下界 Q。 .-> n_quartic_row_cost
  n_cross_endpoint_factor_rectangles -. 跨端回收只有低阶，原端仍须独立支付合数损失。 .-> n_wheel_six_margins
  n_residual_rational_windows -. 在平方根附近的完整单元内展开原素数幂和。 .-> n_high_conductor_cross_terms
  n_high_conductor_cross_terms -. 在每个原双低点控制剩余实部，即可达到冻结积分的门槛。 .-> n_pointwise_outside_floor
  n_complete_gauss_phases -. 完整高导子层使与分母互素的两素目标行逐条非负，余下的行仍须合计。 .-> n_pointwise_outside_floor
  n_residual_rational_windows -. 移去可估部分后，保留同一端点的有符号积分。 .-> n_pointwise_outside_floor
  n_zero_band -. 零带内负部已控制，带外达到 −7M/16 就足够。 .-> n_pointwise_outside_floor
  click n_arcs "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-arcs"
  click n_arc_floor "https://alingse.github.io/goldbach-subproblems/#proof-arc-floor"
  click n_zero_band "https://alingse.github.io/goldbach-subproblems/#proof-zero-band"
  click n_target_free_block "https://alingse.github.io/goldbach-subproblems/#proof-target-free-block"
  click n_square_fixed_shift "https://alingse.github.io/goldbach-subproblems/#proof-square-fixed-shift"
  click n_square_all_shifts "https://alingse.github.io/goldbach-subproblems/#proof-square-all-shifts"
  click n_small_cutoff_cancellation "https://alingse.github.io/goldbach-subproblems/#proof-small-cutoff-cancellation"
  click n_pointwise_outside_floor "https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor"
  click n_residual_rational_windows "https://alingse.github.io/goldbach-subproblems/#proof-residual-rational-windows"
  click n_high_conductor_cross_terms "https://alingse.github.io/goldbach-subproblems/#proof-high-conductor-cross-terms"
  click n_complete_gauss_phases "https://alingse.github.io/goldbach-subproblems/#proof-complete-gauss-phases"
  click n_single_octave_prime_rows "https://alingse.github.io/goldbach-subproblems/#proof-single-octave-prime-rows"
  click n_quartic_row_cost "https://alingse.github.io/goldbach-subproblems/#proof-quartic-row-cost"
  click n_expanded_arc_remainder "https://alingse.github.io/goldbach-subproblems/#proof-expanded-arc-remainder"
  click n_rough_selected_starts "https://alingse.github.io/goldbach-subproblems/#proof-rough-selected-starts"
  click n_cross_endpoint_factor_rectangles "https://alingse.github.io/goldbach-subproblems/#proof-cross-endpoint-factor-rectangles"
  click n_wheel_six_margins "https://alingse.github.io/goldbach-subproblems/#proof-wheel-six-margins"
  click n_paired_quadratic_tests "https://alingse.github.io/goldbach-subproblems/#proof-paired-quadratic-tests"
  click n_centered_outer_floor "https://alingse.github.io/goldbach-subproblems/#proof-centered-outer-floor"
  click n_reflected_selberg_mass "https://alingse.github.io/goldbach-subproblems/#proof-reflected-selberg-mass"
  click n_outer_positive_window_complement "https://alingse.github.io/goldbach-subproblems/#proof-outer-positive-window-complement"
  click n_periodic_prime_margins "https://alingse.github.io/goldbach-subproblems/#proof-periodic-prime-margins"
  click n_signed_matched_near_lines "https://alingse.github.io/goldbach-subproblems/#proof-signed-matched-near-lines"
  click n_major_arc "https://alingse.github.io/goldbach-subproblems/#proof-major-arc"
  click n_endpoint_weights "https://alingse.github.io/goldbach-subproblems/#proof-endpoint-weights"
  click n_phase_slices "https://alingse.github.io/goldbach-subproblems/#proof-phase-slices"
  classDef open fill:#fff0e8,stroke:#a74d26,color:#20332d
  classDef partial fill:#fff5d9,stroke:#98721c,color:#20332d
  classDef proved fill:#e2f3e9,stroke:#397655,color:#20332d
  classDef conditional fill:#e6effa,stroke:#496895,color:#20332d
  classDef closed fill:#eeeaf3,stroke:#745b88,color:#20332d
  classDef branch fill:#ebece7,stroke:#777e73,color:#20332d
```

在交互图查看本支各命题的适用范围和证明。

- [第 50 项 · 在每个原双低点给余弧留下正余量](https://alingse.github.io/goldbach-subproblems/#proof-arc-floor)
- [50.1 · 相位零带内的负部小于 M/16](https://alingse.github.io/goldbach-subproblems/#proof-zero-band)
- [50.2 · 避开两条目标线的正块可以任意大，余块承担差额](https://alingse.github.io/goldbach-subproblems/#proof-target-free-block)
- [50.3 · 平方起点固定步长的两端，及下端对全部步长的覆盖](https://alingse.github.io/goldbach-subproblems/#proof-square-fixed-shift)
- [50.4 · 平方起点的两个端点同时覆盖全部合法步长](https://alingse.github.io/goldbach-subproblems/#proof-square-all-shifts)
- [50.5 · 小截点的同一合数标签正负两项逐行相消](https://alingse.github.io/goldbach-subproblems/#proof-small-cutoff-cancellation)
- [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)
- [50.7 · 每个原端点可移去的有理窗口](https://alingse.github.io/goldbach-subproblems/#proof-residual-rational-windows)
- [50.8 · 两个原端点只剩高导子特征的交叉项](https://alingse.github.io/goldbach-subproblems/#proof-high-conductor-cross-terms)
- [50.9 · 完整高导子层的目标行与非目标行](https://alingse.github.io/goldbach-subproblems/#proof-complete-gauss-phases)
- [50.10 · 在一段余弧窗读出两个原端的真权](https://alingse.github.io/goldbach-subproblems/#proof-single-octave-prime-rows)
- [50.11 · 独立四次和下界怎样与逐格人数合用](https://alingse.github.io/goldbach-subproblems/#proof-quartic-row-cost)
- [50.12 · 独立下估扩充主弧外的四次加权净额](https://alingse.github.io/goldbach-subproblems/#proof-expanded-arc-remainder)
- [用短窗内的试除人数确定一个可过门的起点](https://alingse.github.io/goldbach-subproblems/#proof-rough-selected-starts)
- [半素矩形能在另一端收回真权吗](https://alingse.github.io/goldbach-subproblems/#proof-cross-endpoint-factor-rectangles)
- [步长 6 · 在指定两端用两笔人数保住真对](https://alingse.github.io/goldbach-subproblems/#proof-wheel-six-margins)
- [固定平方同余检验在每个原端控制误报](https://alingse.github.io/goldbach-subproblems/#proof-paired-quadratic-tests)
- [真半素的最低扣费怎样放宽逐点门槛](https://alingse.github.io/goldbach-subproblems/#proof-centered-outer-floor)
- [用二阶、三阶权消去极外表的半素数](https://alingse.github.io/goldbach-subproblems/#proof-reflected-selberg-mass)
- [扣除非目标相消后，极外表还保留多少原目标权](https://alingse.github.io/goldbach-subproblems/#proof-outer-positive-window-complement)
- [同余格中的单侧人数能保证多少原配对](https://alingse.github.io/goldbach-subproblems/#proof-periodic-prime-margins)
- [匹配后保留的有符号和线](https://alingse.github.io/goldbach-subproblems/#proof-signed-matched-near-lines)
- [冻结窄主弧已有统一正下界](https://alingse.github.io/goldbach-subproblems/#proof-major-arc)
- [第 10 项 · 两端可用不同的筛选多项式](https://alingse.github.io/goldbach-subproblems/#proof-endpoint-weights)
- [只改相位区间，净额仍按整段固定比例分配](https://alingse.github.io/goldbach-subproblems/#proof-phase-slices)

<a id="branch-candidates"></a>

## 从同一候选表中分出真素数与半素数

在指定端点逐行计数。真素数和两个素数的乘积都能通过初筛，只有分清两者的净权才可用于父题。

```mermaid
flowchart LR
  n_candidates["从同一候选表中分出真素数与半素数"]:::branch
  n_candidate_floor["部分交付 · 第 49 项 · 从两个中央候选表中保住真素配对"]:::partial
  n_remote_prime_differences["部分交付 · 两个远素数的非零差能辨识多少原候选"]:::partial
  n_semiprime_rescue_offsets["部分交付 · 同一端点上，从半素数位置出发要试多少偏移"]:::partial
  n_crossed_prime_margins["已证 · 49.1 · 两侧分组不同，能保证多少双素行"]:::proved
  n_disjoint_physical_credit["条件推论 · 49.2 · 在同一原点合计中央、外段和预留窄带的真权"]:::conditional
  n_midpoint_mixed_semiprimes["待证 · 中点两侧的半素数能补回多少重复扣除的行"]:::open
  n_same_start_central_outer["条件推论 · 中央净人数与极外正部在同一起点合过门槛"]:::conditional
  n_rough_fifth_local_factor["已证 · 五次根粗伙伴的候选数保留完整公因数修正"]:::proved
  n_w6_sieve_survivors["部分交付 · 步长六的两张表筛到哪里足以恢复真素数对"]:::partial
  n_three_prime_complements["部分交付 · 扣清三因子后，各原端还有多少素数或半素数补数"]:::partial
  n_central_first_sieve_loss["待证 · 同一中央半窗的浅筛与首次剥离"]:::open
  n_small_tail["条件推论 · 带外半素数的实际计数给出条件性门槛"]:::conditional
  n_tag_parity["部分交付 · 第 37 项 · 两端在同一候选上估计 Liouville 符号"]:::partial
  n_reflection_covariance["部分交付 · 第 28 项 · 真首加数两侧的变号能保住多少真素权"]:::partial
  n_common_partner["部分交付 · 第 26、33、34 项 · 相同整数伙伴能否同时约束两组候选"]:::partial
  n_three_factor_tail["部分交付 · 第 38 项 · 把大除数尾折回平衡三素因子行"]:::partial
  n_fermat_base["部分交付 · 第 42 项 · 用另一加数作底数，限制三素因子误报"]:::partial
  n_quotient_colors["部分交付 · 第 40 项 · 完整乘积符号的节省等于两组较小权的两倍"]:::partial
  n_single_quotient["部分交付 · 第 44 项 · 用同一整数商的费马检验扣去半素误报"]:::partial
  n_candidates --- n_candidate_floor
  n_candidate_floor --- n_remote_prime_differences
  n_candidate_floor --- n_semiprime_rescue_offsets
  n_candidate_floor --- n_crossed_prime_margins
  n_candidate_floor --- n_disjoint_physical_credit
  n_disjoint_physical_credit --- n_midpoint_mixed_semiprimes
  n_disjoint_physical_credit --- n_same_start_central_outer
  n_disjoint_physical_credit --- n_rough_fifth_local_factor
  n_candidate_floor --- n_w6_sieve_survivors
  n_w6_sieve_survivors --- n_three_prime_complements
  n_disjoint_physical_credit --- n_central_first_sieve_loss
  n_candidate_floor --- n_small_tail
  n_candidate_floor --- n_tag_parity
  n_candidates --- n_reflection_covariance
  n_tag_parity --- n_common_partner
  n_reflection_covariance --- n_three_factor_tail
  n_three_factor_tail --- n_fermat_base
  n_tag_parity --- n_quotient_colors
  n_tag_parity --- n_single_quotient
  n_three_prime_complements -. 各端在原首素区间扣清三因子和素平方，余下的合数费用集中到实际半素数。 .-> n_w6_sieve_survivors
  n_crossed_prime_margins -. 在同一候选行集内用交叉分组算人数，再乘该处的有序真权下界。 .-> n_disjoint_physical_credit
  n_remote_prime_differences -. 按不重的原位置扣除近平衡半素数误报后，可将检测分数的下界换成双素人数。 .-> n_candidate_floor
  n_semiprime_rescue_offsets -. 固定原端点，从粗半素数位置平移后只以恢复的不同真素数对计权。 .-> n_candidate_floor
  click n_candidates "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-candidates"
  click n_candidate_floor "https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor"
  click n_remote_prime_differences "https://alingse.github.io/goldbach-subproblems/#proof-remote-prime-differences"
  click n_semiprime_rescue_offsets "https://alingse.github.io/goldbach-subproblems/#proof-semiprime-rescue-offsets"
  click n_crossed_prime_margins "https://alingse.github.io/goldbach-subproblems/#proof-crossed-prime-margins"
  click n_disjoint_physical_credit "https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit"
  click n_midpoint_mixed_semiprimes "https://alingse.github.io/goldbach-subproblems/#proof-midpoint-mixed-semiprimes"
  click n_same_start_central_outer "https://alingse.github.io/goldbach-subproblems/#proof-same-start-central-outer"
  click n_rough_fifth_local_factor "https://alingse.github.io/goldbach-subproblems/#proof-rough-fifth-local-factor"
  click n_w6_sieve_survivors "https://alingse.github.io/goldbach-subproblems/#proof-w6-sieve-survivors"
  click n_three_prime_complements "https://alingse.github.io/goldbach-subproblems/#proof-three-prime-complements"
  click n_central_first_sieve_loss "https://alingse.github.io/goldbach-subproblems/#proof-central-first-sieve-loss"
  click n_small_tail "https://alingse.github.io/goldbach-subproblems/#proof-small-tail"
  click n_tag_parity "https://alingse.github.io/goldbach-subproblems/#proof-tag-parity"
  click n_reflection_covariance "https://alingse.github.io/goldbach-subproblems/#proof-reflection-covariance"
  click n_common_partner "https://alingse.github.io/goldbach-subproblems/#proof-common-partner"
  click n_three_factor_tail "https://alingse.github.io/goldbach-subproblems/#proof-three-factor-tail"
  click n_fermat_base "https://alingse.github.io/goldbach-subproblems/#proof-fermat-base"
  click n_quotient_colors "https://alingse.github.io/goldbach-subproblems/#proof-quotient-colors"
  click n_single_quotient "https://alingse.github.io/goldbach-subproblems/#proof-single-quotient"
  classDef open fill:#fff0e8,stroke:#a74d26,color:#20332d
  classDef partial fill:#fff5d9,stroke:#98721c,color:#20332d
  classDef proved fill:#e2f3e9,stroke:#397655,color:#20332d
  classDef conditional fill:#e6effa,stroke:#496895,color:#20332d
  classDef closed fill:#eeeaf3,stroke:#745b88,color:#20332d
  classDef branch fill:#ebece7,stroke:#777e73,color:#20332d
```

在交互图查看本支各命题的适用范围和证明。

- [第 49 项 · 从两个中央候选表中保住真素配对](https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor)
- [两个远素数的非零差能辨识多少原候选](https://alingse.github.io/goldbach-subproblems/#proof-remote-prime-differences)
- [同一端点上，从半素数位置出发要试多少偏移](https://alingse.github.io/goldbach-subproblems/#proof-semiprime-rescue-offsets)
- [49.1 · 两侧分组不同，能保证多少双素行](https://alingse.github.io/goldbach-subproblems/#proof-crossed-prime-margins)
- [49.2 · 在同一原点合计中央、外段和预留窄带的真权](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit)
- [中点两侧的半素数能补回多少重复扣除的行](https://alingse.github.io/goldbach-subproblems/#proof-midpoint-mixed-semiprimes)
- [中央净人数与极外正部在同一起点合过门槛](https://alingse.github.io/goldbach-subproblems/#proof-same-start-central-outer)
- [五次根粗伙伴的候选数保留完整公因数修正](https://alingse.github.io/goldbach-subproblems/#proof-rough-fifth-local-factor)
- [步长六的两张表筛到哪里足以恢复真素数对](https://alingse.github.io/goldbach-subproblems/#proof-w6-sieve-survivors)
- [扣清三因子后，各原端还有多少素数或半素数补数](https://alingse.github.io/goldbach-subproblems/#proof-three-prime-complements)
- [同一中央半窗的浅筛与首次剥离](https://alingse.github.io/goldbach-subproblems/#proof-central-first-sieve-loss)
- [带外半素数的实际计数给出条件性门槛](https://alingse.github.io/goldbach-subproblems/#proof-small-tail)
- [第 37 项 · 两端在同一候选上估计 Liouville 符号](https://alingse.github.io/goldbach-subproblems/#proof-tag-parity)
- [第 28 项 · 真首加数两侧的变号能保住多少真素权](https://alingse.github.io/goldbach-subproblems/#proof-reflection-covariance)
- [第 26、33、34 项 · 相同整数伙伴能否同时约束两组候选](https://alingse.github.io/goldbach-subproblems/#proof-common-partner)
- [第 38 项 · 把大除数尾折回平衡三素因子行](https://alingse.github.io/goldbach-subproblems/#proof-three-factor-tail)
- [第 42 项 · 用另一加数作底数，限制三素因子误报](https://alingse.github.io/goldbach-subproblems/#proof-fermat-base)
- [第 40 项 · 完整乘积符号的节省等于两组较小权的两倍](https://alingse.github.io/goldbach-subproblems/#proof-quotient-colors)
- [第 44 项 · 用同一整数商的费马检验扣去半素误报](https://alingse.github.io/goldbach-subproblems/#proof-single-quotient)

<a id="branch-low-points"></a>

## 在原低点集合上计数、传回与排除

事前固定步长、短窗和门槛。一个邻点或另一个样本达标后，仍要核对原目标中哪些点真正受益。

```mermaid
flowchart LR
  n_low_points["在原低点集合上计数、传回与排除"]:::branch
  n_fixed_low_set["待证 · 固定 W=2，原困难集合至少有多少点通过"]:::open
  n_adjacent_count["部分交付 · 第 51 项 · 同一短窗内相距 2 的两端能同时低多少次"]:::partial
  n_no_carry_budget["已证 · 51.1 · 加法不进位时，两端共用单端名额"]:::proved
  n_paired_fourth_budget["已证 · 51.2 · 固定步长，两端亏损共用四次矩"]:::proved
  n_local_sixth_budget["已证 · 51.3 · 两倍平方起点在预定短窗的六次矩界"]:::proved
  n_phase_orbit_budget["已证 · 51.4 · 固定模六类，在三点轨道分配相位"]:::proved
  n_singleton_moment_barrier["已结项 · 51.5 · 单点能迫使余弧绝对四次矩保持多大"]:::closed
  n_pointwise_low_recovery["待证 · 51.6 · 在指定下端低点中，数出上端真正达标的人数"]:::open
  n_central_prefix_saving["条件推论 · 同一双端中央矩阵比空表低多少即可过门"]:::conditional
  n_square_progression_mean["条件推论 · 51.7 · 平方偏移中两端各自达标的成员有多少"]:::conditional
  n_original_set_audit["待证 · 51.8 · 在原困难成员上核实新增，或证明该集合为空"]:::open
  n_gate_difference["部分交付 · 第 6 项 · 较小公因子修正能增加哪些已覆盖点"]:::partial
  n_anchor_shared_primes["部分交付 · 指定起点能在多少邻点找到同一枚首素数"]:::partial
  n_lower_list_shift_leakage["部分交付 · 下端完整真权不足的名单中，哪些原上端能补足"]:::partial
  n_joint_mixed_residual["待证 · 51.8 · 同一个起点上两种失败能重合多少"]:::open
  n_digit_sphere_mixed_gates["条件推论 · 同一份翻位名单能否同时通过两道门"]:::conditional
  n_single_endpoint_prime_margins["已结项 · 单侧素数统计能辨别孤立双低吗"]:::closed
  n_mixed_label_deficit["部分交付 · 51.8.1 · 混合不足者必须留下多少逐标签亏损"]:::partial
  n_convolution_low_count["条件推论 · 高阶卷积降低两张名单各自的例外数"]:::conditional
  n_low_list_conditional_weight["待证 · 51.8.2 · 在原双低名单上估计这些亏损"]:::open
  n_mixed_enough_net["待证 · 51.8.3 · 混合充足时把中央人数兑现为原真权"]:::open
  n_rest_denominator_loss["待证 · 51.8.4 · 在剩余分母片上排除共同门失守所需的负额"]:::open
  n_selected_nearby_tables["已证 · 多少张合法近邻表能恢复原端点已有的真素行"]:::proved
  n_finite_neighbor_interval["已证 · 第 26 项 · 两张旁表在 524,292 个指定端点上给出真权"]:::proved
  n_high_d_partner_count["已证 · 第 49 项 · 用原端点的合数表判定真素权"]:::proved
  n_semiprime_coordinate_reuse["已结项 · 第 49 项 · 直接复用半素数表的坐标能找到多少双素权"]:::closed
  n_paired_cost_on_low_list["部分交付 · 第 51 项 · 原低名单中有多少成员还能双端失败"]:::partial
  n_shift_obstruction["已结项 · 第 30 项 · 一个邻近好目标传不回线性原权"]:::closed
  n_nested_rows["条件推论 · 同一端点的 45 个嵌套筛限可合并为一个判据"]:::conditional
  n_low_points --- n_fixed_low_set
  n_fixed_low_set --- n_adjacent_count
  n_adjacent_count --- n_no_carry_budget
  n_adjacent_count --- n_paired_fourth_budget
  n_adjacent_count --- n_local_sixth_budget
  n_adjacent_count --- n_phase_orbit_budget
  n_adjacent_count --- n_singleton_moment_barrier
  n_adjacent_count --- n_pointwise_low_recovery
  n_pointwise_low_recovery --- n_central_prefix_saving
  n_adjacent_count --- n_square_progression_mean
  n_adjacent_count --- n_original_set_audit
  n_fixed_low_set --- n_gate_difference
  n_joint_mixed_residual --- n_anchor_shared_primes
  n_joint_mixed_residual --- n_lower_list_shift_leakage
  n_original_set_audit --- n_joint_mixed_residual
  n_joint_mixed_residual --- n_digit_sphere_mixed_gates
  n_joint_mixed_residual --- n_single_endpoint_prime_margins
  n_joint_mixed_residual --- n_mixed_label_deficit
  n_joint_mixed_residual --- n_convolution_low_count
  n_joint_mixed_residual --- n_low_list_conditional_weight
  n_original_set_audit --- n_mixed_enough_net
  n_original_set_audit --- n_rest_denominator_loss
  n_fixed_low_set --- n_selected_nearby_tables
  n_selected_nearby_tables --- n_finite_neighbor_interval
  n_fixed_low_set --- n_high_d_partner_count
  n_fixed_low_set --- n_semiprime_coordinate_reuse
  n_pointwise_low_recovery --- n_paired_cost_on_low_list
  n_fixed_low_set --- n_shift_obstruction
  n_fixed_low_set --- n_nested_rows
  n_convolution_low_count -. 真实交集人数须与两张名单各自的新卷积上界比较。 .-> n_low_list_conditional_weight
  n_mixed_label_deficit -. 每名混合不足者都贡献固定比例的非负亏损。 .-> n_low_list_conditional_weight
  n_low_list_conditional_weight -. 条件总量除以每人最低贡献，给双名单交集一个可比较的上界。 .-> n_joint_mixed_residual
  n_mixed_enough_net -. 混合充足的成员扣清中央费用，或加同点极外权后直接验原门。 .-> n_original_set_audit
  n_rest_denominator_loss -. 在任何剩余子族排除其余分母的必要负额，即可在该子族排除共同门失守。 .-> n_original_set_audit
  n_digit_sphere_mixed_gates -. 在同一翻位子族上，同时验两个端点的混合人数和外段真权，得到局部的共同例外界。 .-> n_joint_mixed_residual
  n_lower_list_shift_leakage -. 在同一个非空下端不足名单上扣除平均移出人数，余下的正数才计为原成员。 .-> n_original_set_audit
  n_anchor_shared_primes -. 原处亏损会迫使同一批邻点的两列共享读数同时偏低。 .-> n_joint_mixed_residual
  n_high_d_partner_count -. 在原端点一旦满足高 d 条件，该端的真权就足以支付这一对的下界。 .-> n_pointwise_low_recovery
  n_square_progression_mean -. 短块有正比例实际通过者；较长二次块有 K−o(K) 个下标两端各过线，指定中心仍可能例外。 .-> n_pointwise_low_recovery
  n_central_prefix_saving -. 同一点一旦取得矩阵节省，就能直接换算成真素配对权。 .-> n_pointwise_low_recovery
  n_no_carry_budget -. 用构型中实际成员数核算可收回的起点。 .-> n_pointwise_low_recovery
  n_paired_fourth_budget -. 固定同一测试集和预算，加入模类的周期性。 .-> n_phase_orbit_budget
  n_local_sixth_budget -. 在平方短窗用六矩预算替代四矩预算。 .-> n_phase_orbit_budget
  n_phase_orbit_budget -. 将双低人数上界与原分母 d 比较。 .-> n_pointwise_low_recovery
  click n_low_points "https://github.com/alingse/goldbach-subproblems/blob/main/notes/proof-tree-mermaid.md#branch-low-points"
  click n_fixed_low_set "https://alingse.github.io/goldbach-subproblems/#proof-fixed-low-set"
  click n_adjacent_count "https://alingse.github.io/goldbach-subproblems/#proof-adjacent-count"
  click n_no_carry_budget "https://alingse.github.io/goldbach-subproblems/#proof-no-carry-budget"
  click n_paired_fourth_budget "https://alingse.github.io/goldbach-subproblems/#proof-paired-fourth-budget"
  click n_local_sixth_budget "https://alingse.github.io/goldbach-subproblems/#proof-local-sixth-budget"
  click n_phase_orbit_budget "https://alingse.github.io/goldbach-subproblems/#proof-phase-orbit-budget"
  click n_singleton_moment_barrier "https://alingse.github.io/goldbach-subproblems/#proof-singleton-moment-barrier"
  click n_pointwise_low_recovery "https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery"
  click n_central_prefix_saving "https://alingse.github.io/goldbach-subproblems/#proof-central-prefix-saving"
  click n_square_progression_mean "https://alingse.github.io/goldbach-subproblems/#proof-square-progression-mean"
  click n_original_set_audit "https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit"
  click n_gate_difference "https://alingse.github.io/goldbach-subproblems/#proof-gate-difference"
  click n_anchor_shared_primes "https://alingse.github.io/goldbach-subproblems/#proof-anchor-shared-primes"
  click n_lower_list_shift_leakage "https://alingse.github.io/goldbach-subproblems/#proof-lower-list-shift-leakage"
  click n_joint_mixed_residual "https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual"
  click n_digit_sphere_mixed_gates "https://alingse.github.io/goldbach-subproblems/#proof-digit-sphere-mixed-gates"
  click n_single_endpoint_prime_margins "https://alingse.github.io/goldbach-subproblems/#proof-single-endpoint-prime-margins"
  click n_mixed_label_deficit "https://alingse.github.io/goldbach-subproblems/#proof-mixed-label-deficit"
  click n_convolution_low_count "https://alingse.github.io/goldbach-subproblems/#proof-convolution-low-count"
  click n_low_list_conditional_weight "https://alingse.github.io/goldbach-subproblems/#proof-low-list-conditional-weight"
  click n_mixed_enough_net "https://alingse.github.io/goldbach-subproblems/#proof-mixed-enough-net"
  click n_rest_denominator_loss "https://alingse.github.io/goldbach-subproblems/#proof-rest-denominator-loss"
  click n_selected_nearby_tables "https://alingse.github.io/goldbach-subproblems/#proof-selected-nearby-tables"
  click n_finite_neighbor_interval "https://alingse.github.io/goldbach-subproblems/#proof-finite-neighbor-interval"
  click n_high_d_partner_count "https://alingse.github.io/goldbach-subproblems/#proof-high-d-partner-count"
  click n_semiprime_coordinate_reuse "https://alingse.github.io/goldbach-subproblems/#proof-semiprime-coordinate-reuse"
  click n_paired_cost_on_low_list "https://alingse.github.io/goldbach-subproblems/#proof-paired-cost-on-low-list"
  click n_shift_obstruction "https://alingse.github.io/goldbach-subproblems/#proof-shift-obstruction"
  click n_nested_rows "https://alingse.github.io/goldbach-subproblems/#proof-nested-rows"
  classDef open fill:#fff0e8,stroke:#a74d26,color:#20332d
  classDef partial fill:#fff5d9,stroke:#98721c,color:#20332d
  classDef proved fill:#e2f3e9,stroke:#397655,color:#20332d
  classDef conditional fill:#e6effa,stroke:#496895,color:#20332d
  classDef closed fill:#eeeaf3,stroke:#745b88,color:#20332d
  classDef branch fill:#ebece7,stroke:#777e73,color:#20332d
```

在交互图查看本支各命题的适用范围和证明。

- [固定 W=2，原困难集合至少有多少点通过](https://alingse.github.io/goldbach-subproblems/#proof-fixed-low-set)
- [第 51 项 · 同一短窗内相距 2 的两端能同时低多少次](https://alingse.github.io/goldbach-subproblems/#proof-adjacent-count)
- [51.1 · 加法不进位时，两端共用单端名额](https://alingse.github.io/goldbach-subproblems/#proof-no-carry-budget)
- [51.2 · 固定步长，两端亏损共用四次矩](https://alingse.github.io/goldbach-subproblems/#proof-paired-fourth-budget)
- [51.3 · 两倍平方起点在预定短窗的六次矩界](https://alingse.github.io/goldbach-subproblems/#proof-local-sixth-budget)
- [51.4 · 固定模六类，在三点轨道分配相位](https://alingse.github.io/goldbach-subproblems/#proof-phase-orbit-budget)
- [51.5 · 单点能迫使余弧绝对四次矩保持多大](https://alingse.github.io/goldbach-subproblems/#proof-singleton-moment-barrier)
- [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)
- [同一双端中央矩阵比空表低多少即可过门](https://alingse.github.io/goldbach-subproblems/#proof-central-prefix-saving)
- [51.7 · 平方偏移中两端各自达标的成员有多少](https://alingse.github.io/goldbach-subproblems/#proof-square-progression-mean)
- [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)
- [第 6 项 · 较小公因子修正能增加哪些已覆盖点](https://alingse.github.io/goldbach-subproblems/#proof-gate-difference)
- [指定起点能在多少邻点找到同一枚首素数](https://alingse.github.io/goldbach-subproblems/#proof-anchor-shared-primes)
- [下端完整真权不足的名单中，哪些原上端能补足](https://alingse.github.io/goldbach-subproblems/#proof-lower-list-shift-leakage)
- [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)
- [同一份翻位名单能否同时通过两道门](https://alingse.github.io/goldbach-subproblems/#proof-digit-sphere-mixed-gates)
- [单侧素数统计能辨别孤立双低吗](https://alingse.github.io/goldbach-subproblems/#proof-single-endpoint-prime-margins)
- [51.8.1 · 混合不足者必须留下多少逐标签亏损](https://alingse.github.io/goldbach-subproblems/#proof-mixed-label-deficit)
- [高阶卷积降低两张名单各自的例外数](https://alingse.github.io/goldbach-subproblems/#proof-convolution-low-count)
- [51.8.2 · 在原双低名单上估计这些亏损](https://alingse.github.io/goldbach-subproblems/#proof-low-list-conditional-weight)
- [51.8.3 · 混合充足时把中央人数兑现为原真权](https://alingse.github.io/goldbach-subproblems/#proof-mixed-enough-net)
- [51.8.4 · 在剩余分母片上排除共同门失守所需的负额](https://alingse.github.io/goldbach-subproblems/#proof-rest-denominator-loss)
- [多少张合法近邻表能恢复原端点已有的真素行](https://alingse.github.io/goldbach-subproblems/#proof-selected-nearby-tables)
- [第 26 项 · 两张旁表在 524,292 个指定端点上给出真权](https://alingse.github.io/goldbach-subproblems/#proof-finite-neighbor-interval)
- [第 49 项 · 用原端点的合数表判定真素权](https://alingse.github.io/goldbach-subproblems/#proof-high-d-partner-count)
- [第 49 项 · 直接复用半素数表的坐标能找到多少双素权](https://alingse.github.io/goldbach-subproblems/#proof-semiprime-coordinate-reuse)
- [第 51 项 · 原低名单中有多少成员还能双端失败](https://alingse.github.io/goldbach-subproblems/#proof-paired-cost-on-low-list)
- [第 30 项 · 一个邻近好目标传不回线性原权](https://alingse.github.io/goldbach-subproblems/#proof-shift-obstruction)
- [同一端点的 45 个嵌套筛限可合并为一个判据](https://alingse.github.io/goldbach-subproblems/#proof-nested-rows)

## 各结果的直接用途

- [预选十二次幂附近的无条件小步长与最大步长](https://alingse.github.io/goldbach-subproblems/#proof-unconditional-wheel-windows) → [对数窗的不同步长能否各用不同的加数](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-logarithmic-steps)（在预选进程的原两端附近，每个偶数均有足量真权，可以同时分配全局不重用的真素数对。）。
- [单对数窗中有正比例好步长的起点有多少](https://alingse.github.io/goldbach-subproblems/#proof-log-window-exceptions) → [对数窗的不同步长能否各用不同的加数](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-logarithmic-steps)（对已有合计真权的原起点，可以同时保留每步的陈氏配额和正比例步长的真素配额。）。
- [任意对数窗中至多一个偶数缺少足额主弧](https://alingse.github.io/goldbach-subproblems/#proof-log-window-major-arcs) → [任意起点在 N 加一个对数以内能否找到好步长](https://alingse.github.io/goldbach-subproblems/#proof-logarithmic-step-menu)（在同一起点的合法上端中至多去掉一个，就有足额主弧总和；尚需同批次弧的单侧下界。）。
- [单对数窗中有正比例好步长的起点有多少](https://alingse.github.io/goldbach-subproblems/#proof-log-window-exceptions) → [任意起点在 N 加一个对数以内能否找到好步长](https://alingse.github.io/goldbach-subproblems/#proof-logarithmic-step-menu)（给出单对数窗口可能失守的起点数，剩余起点须逐点处理。）。
- [步长六的两张表筛到哪里足以恢复真素数对](https://alingse.github.io/goldbach-subproblems/#proof-w6-sieve-survivors) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（两端各筛到自己的截止后，若合计仍有足量的行，便可兑现固定步长六的真权。）。
- [扣清三因子后，各原端还有多少素数或半素数补数](https://alingse.github.io/goldbach-subproblems/#proof-three-prime-complements) → [步长六的两张表筛到哪里足以恢复真素数对](https://alingse.github.io/goldbach-subproblems/#proof-w6-sieve-survivors)（各端在原首素区间扣清三因子和素平方，余下的合数费用集中到实际半素数。）。
- [高阶卷积降低两张名单各自的例外数](https://alingse.github.io/goldbach-subproblems/#proof-convolution-low-count) → [51.8.2 · 在原双低名单上估计这些亏损](https://alingse.github.io/goldbach-subproblems/#proof-low-list-conditional-weight)（真实交集人数须与两张名单各自的新卷积上界比较。）。
- [51.8.1 · 混合不足者必须留下多少逐标签亏损](https://alingse.github.io/goldbach-subproblems/#proof-mixed-label-deficit) → [51.8.2 · 在原双低名单上估计这些亏损](https://alingse.github.io/goldbach-subproblems/#proof-low-list-conditional-weight)（每名混合不足者都贡献固定比例的非负亏损。）。
- [51.8.2 · 在原双低名单上估计这些亏损](https://alingse.github.io/goldbach-subproblems/#proof-low-list-conditional-weight) → [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)（条件总量除以每人最低贡献，给双名单交集一个可比较的上界。）。
- [51.8.3 · 混合充足时把中央人数兑现为原真权](https://alingse.github.io/goldbach-subproblems/#proof-mixed-enough-net) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（混合充足的成员扣清中央费用，或加同点极外权后直接验原门。）。
- [真半素的最低扣费怎样放宽逐点门槛](https://alingse.github.io/goldbach-subproblems/#proof-centered-outer-floor) → [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)（独立估计混合不足名单上的两端亏损乘积总量，才能把逐段必要条件转成真实交集人数界。）。
- [51.8.4 · 在剩余分母片上排除共同门失守所需的负额](https://alingse.github.io/goldbach-subproblems/#proof-rest-denominator-loss) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（在任何剩余子族排除其余分母的必要负额，即可在该子族排除共同门失守。）。
- [49.1 · 两侧分组不同，能保证多少双素行](https://alingse.github.io/goldbach-subproblems/#proof-crossed-prime-margins) → [49.2 · 在同一原点合计中央、外段和预留窄带的真权](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit)（在同一候选行集内用交叉分组算人数，再乘该处的有序真权下界。）。
- [49.2 · 在同一原点合计中央、外段和预留窄带的真权](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit) → [50.12 · 独立下估扩充主弧外的四次加权净额](https://alingse.github.io/goldbach-subproblems/#proof-expanded-arc-remainder)（在同一预定等差类的每个原点对上，已认证的剩余真权 B 可抵扣光滑补权所需的下界。）。
- [49.2 · 在同一原点合计中央、外段和预留窄带的真权](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit) → [50.11 · 独立四次和下界怎样与逐格人数合用](https://alingse.github.io/goldbach-subproblems/#proof-quartic-row-cost)（已认证的真行单列，或用同格人数收紧交集范围，扣回已计的份额。）。
- [50.12 · 独立下估扩充主弧外的四次加权净额](https://alingse.github.io/goldbach-subproblems/#proof-expanded-arc-remainder) → [50.11 · 独立四次和下界怎样与逐格人数合用](https://alingse.github.io/goldbach-subproblems/#proof-quartic-row-cost)（将主弧和整个余弧的独立下界相加，得到同点可用的四次和下界 Q。）。
- [49.2 · 在同一原点合计中央、外段和预留窄带的真权](https://alingse.github.io/goldbach-subproblems/#proof-disjoint-physical-credit) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（B 独自过门的成员可按原名单直接计数。）。
- [50.11 · 独立四次和下界怎样与逐格人数合用](https://alingse.github.io/goldbach-subproblems/#proof-quartic-row-cost) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（在同一成员有独立四次和与人数证书时，合并后核实际过门人数。）。
- [50.12 · 独立下估扩充主弧外的四次加权净额](https://alingse.github.io/goldbach-subproblems/#proof-expanded-arc-remainder) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（在 49.2 尚有缺口的同一原成员上，用两端余弧的净额补足。）。
- [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（同一固定正常数下，覆盖全部剩余原点或证明其为空，才能接回相应范围的逐点结论。）。
- [2.1 · 固定每个起点，几乎所有合法步长的上端各自达标](https://alingse.github.io/goldbach-subproblems/#proof-fixed-start-wheel-steps) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（对每个大偶数起点，已过线的每个上端可单独支付该步长的父题权重。）。
- [第 49 项 · 直接复用半素数表的坐标能找到多少双素权](https://alingse.github.io/goldbach-subproblems/#proof-semiprime-coordinate-reuse) → [50.10 · 在一段余弧窗读出两个原端的真权](https://alingse.github.io/goldbach-subproblems/#proof-single-octave-prime-rows)（在模六子族中，H 的坐标删去后仍可使用 F 的窗口，主项改变 o(X)。）。
- [50.10 · 在一段余弧窗读出两个原端的真权](https://alingse.github.io/goldbach-subproblems/#proof-single-octave-prime-rows) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（模四公式适用于全部合法步长。若能独立下估该窗积分并带回共同因子权重，即可接回原点对。）。
- [第 50 项 · 在每个原双低点给余弧留下正余量](https://alingse.github.io/goldbach-subproblems/#proof-arc-floor) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（余弧下界给出逐点三选一中的两条路径。）。
- [步长 6 · 在指定两端用两笔人数保住真对](https://alingse.github.io/goldbach-subproblems/#proof-wheel-six-margins) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（在原 N、N+6 的预定格上给足两端净人数，可乘回对数权支付该起点的父题门槛。）。
- [第 49 项 · 从两个中央候选表中保住真素配对](https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（同端真素人数乘回对数可给直接真权。）。
- [十二次幂附近短窗中，小模数的每个首素类都有真权下界](https://alingse.github.io/goldbach-subproblems/#proof-polylog-wheel-classes) → [真实边界大模数中，固定正比例的类有足量真权](https://alingse.github.io/goldbach-subproblems/#proof-large-wheel-classes)（在已有小模类的提升中，用逐类上筛把真权总量转成达标类的比例。）。
- [十二次幂附近短窗中，小模数的每个首素类都有真权下界](https://alingse.github.io/goldbach-subproblems/#proof-polylog-wheel-classes) → [官网拆法 515fb254 · 至少半数首素数类同时积累足量真权](https://alingse.github.io/goldbach-subproblems/#proof-half-classes)（对好下端和多对数范围内的公因数，每个既约类都有足量中央真权。）。
- [十六进制数位中心附近的整段真素数对](https://alingse.github.io/goldbach-subproblems/#proof-hexadecimal-window-coverage) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（好窗内的原窄带真权同时支付全部合法步长，两类旧窗之外仍有定量覆盖。）。
- [十六进制数位中心附近的整段真素数对](https://alingse.github.io/goldbach-subproblems/#proof-hexadecimal-window-coverage) → [好窗中每个相容首素余类各有多少真权](https://alingse.github.io/goldbach-subproblems/#proof-digital-prime-residues)（C 沿用数位整窗的扰动矩，按相容的首素余类重算主项。）。
- [十六进制数位中心附近的整段真素数对](https://alingse.github.io/goldbach-subproblems/#proof-hexadecimal-window-coverage) → [事先确定两条整窗达标的起点序列](https://alingse.github.io/goldbach-subproblems/#proof-frozen-digit-selectors)（B 将数位矩限制到预先冻结大部分位的子族，由此能选定两条序列。）。
- [好窗中每个相容首素余类各有多少真权](https://alingse.github.io/goldbach-subproblems/#proof-digital-prime-residues) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（一端只用一个相容的模 35 首素类，两个原端合计足够付父题。）。
- [事先确定两条整窗达标的起点序列](https://alingse.github.io/goldbach-subproblems/#proof-frozen-digit-selectors) → [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows)（两条事先计算的数位序列提供独立的真权下界，可验筛后四人组成组的实际收获。）。
- [三次起点附近每个偶数的带符号净权](https://alingse.github.io/goldbach-subproblems/#proof-cubic-signed-windows) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（三次中心好窗中每一个原端的带符号净额可直接换取真素权。）。
- [三次起点附近每个偶数的带符号净权](https://alingse.github.io/goldbach-subproblems/#proof-cubic-signed-windows) → [每条指定参数余类里各有多少三次好窗](https://alingse.github.io/goldbach-subproblems/#proof-cubic-progression-windows)（D 保留 E 在原端的同一带符号估计，重算每条参数进程自己的八次矩。）。
- [三次起点附近每个偶数的带符号净权](https://alingse.github.io/goldbach-subproblems/#proof-cubic-signed-windows) → [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows)（E 的好窗给独立真对人数。B 的分组公式遂保证每端至少约 0.0875 Q_T 个合格组。）。
- [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（同一原端点的共同候选窗若有足够的覆盖率，扣去误报后可保证真素数对。）。
- [同一份翻位名单能否同时通过两道门](https://alingse.github.io/goldbach-subproblems/#proof-digit-sphere-mixed-gates) → [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)（在同一翻位子族上，同时验两个端点的混合人数和外段真权，得到局部的共同例外界。）。
- [同一份翻位名单能否同时通过两道门](https://alingse.github.io/goldbach-subproblems/#proof-digit-sphere-mixed-gates) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（I 的好成员各自在 N 与 N+2 收回有序真权，可直接支付该步长。）。
- [单侧素数统计能辨别孤立双低吗](https://alingse.github.io/goldbach-subproblems/#proof-single-endpoint-prime-margins) → [步长 6 · 在指定两端用两笔人数保住真对](https://alingse.github.io/goldbach-subproblems/#proof-wheel-six-margins)（J 的反例保住小模单侧前缀却能清空两条指定和线。原步长 6 的净人数还须读出同一行的两侧。）。
- [旧整数名单上还容许多少双低起点](https://alingse.github.io/goldbach-subproblems/#proof-sidon-window-exceptions) → [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)（在原先构造的同一份整数名单上，任何混合不足与真实双低的交集都受新的双低人数上界约束。）。
- [同一人的物理短窗和四人组能否同时过线](https://alingse.github.io/goldbach-subproblems/#proof-physical-window-hit-moments) → [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows)（真正命中短窗的原成员和有四人组证书的原成员在同一下标上计交。）。
- [每条短进程中有多少原起点能过门](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-four-groups) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（同一进程中这些好起点自身的下端足以支付所有合法步长。）。
- [在同一原起点，步长二和六能互相保证多少完整真权](https://alingse.github.io/goldbach-subproblems/#proof-steps-no-uniform-transfer) → [同一窄带内，下端不足时有多少上端能达标](https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance)（换步长时保留原下端，并在新上端单独验证；完整两端真权之间没有普遍的固定比例。）。
- [两个远素数的非零差能辨识多少原候选](https://alingse.github.io/goldbach-subproblems/#proof-remote-prime-differences) → [第 49 项 · 从两个中央候选表中保住真素配对](https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor)（按不重的原位置扣除近平衡半素数误报后，可将检测分数的下界换成双素人数。）。
- [每条短进程中有多少原起点能过门](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-four-groups) → [同一窄带内，下端不足时有多少上端能达标](https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance)（把短进程的两轴素数方差用于 N+2，并在两端固定同一个更短的首素区间。）。
- [同一窄带内，下端不足时有多少上端能达标](https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（在构造的进程中，这些起点只凭 N+2 在窄带中的真素权就达到步长二的门槛。）。
- [同一窄带内，下端不足时有多少上端能达标](https://alingse.github.io/goldbach-subproblems/#proof-upper-endpoint-dominance) → [下端完整真权不足的名单中，哪些原上端能补足](https://alingse.github.io/goldbach-subproblems/#proof-lower-list-shift-leakage)（若实际下端名单的每个短窗均在构造范围内，可将这些窗口的上端达标比例代入计数引理。）。
- [下端完整真权不足的名单中，哪些原上端能补足](https://alingse.github.io/goldbach-subproblems/#proof-lower-list-shift-leakage) → [51.8 · 在原困难成员上核实新增，或证明该集合为空](https://alingse.github.io/goldbach-subproblems/#proof-original-set-audit)（在同一个非空下端不足名单上扣除平均移出人数，余下的正数才计为原成员。）。
- [四个位置需要多少种平移图样](https://alingse.github.io/goldbach-subproblems/#proof-four-position-patterns) → [两轴占位后的四行分组能认证多少真对](https://alingse.github.io/goldbach-subproblems/#proof-occupied-four-rows)（图样种数给原四人下界方案的必要条件。）。
- [半素矩形能在另一端收回真权吗](https://alingse.github.io/goldbach-subproblems/#proof-cross-endpoint-factor-rectangles) → [步长 6 · 在指定两端用两笔人数保住真对](https://alingse.github.io/goldbach-subproblems/#proof-wheel-six-margins)（跨端回收只有低阶，原端仍须独立支付合数损失。）。
- [五个位置中，真素数能否落在原来那一处](https://alingse.github.io/goldbach-subproblems/#proof-fifth-prime-position) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（逐指定起点控制原位置命中与对照之比，能覆盖固定步长 6。）。
- [每条短进程中有多少原起点能过门](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-four-groups) → [短等差数列中超过 22% 的起点在两张表同时达标](https://alingse.github.io/goldbach-subproblems/#proof-short-progression-two-tables)（两端共用短等差数列上的同一份三角权，由原两端的真素数对估计两张表同时达标的比例。）。
- [指定起点能在多少邻点找到同一枚首素数](https://alingse.github.io/goldbach-subproblems/#proof-anchor-shared-primes) → [51.8 · 同一个起点上两种失败能重合多少](https://alingse.github.io/goldbach-subproblems/#proof-joint-mixed-residual)（原处亏损会迫使同一批邻点的两列共享读数同时偏低。）。
- [固定一个起点，换合法步长还剩多少真权](https://alingse.github.io/goldbach-subproblems/#proof-primorial-step-comparison) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（同一好下标右窗内的各偶端都有原窄带真权，窗口包含这个下标的所有合法步长。）。
- [十二次幂附近的整段偶数同时满足真权渐近式](https://alingse.github.io/goldbach-subproblems/#proof-twelfth-power-windows) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（几乎所有十二次幂附近，前半段每个偶起点的全部合法步长均可直接用真权过门。）。
- [第 42 项 · 用另一加数作底数，限制三素因子误报](https://alingse.github.io/goldbach-subproblems/#proof-fermat-base) → [第 50 项 · 在每个原双低点给余弧留下正余量](https://alingse.github.io/goldbach-subproblems/#proof-arc-floor)（在原端点和原权下替换带外积分的系数。）。
- [第 26 项 · 两张旁表在 524,292 个指定端点上给出真权](https://alingse.github.io/goldbach-subproblems/#proof-finite-neighbor-interval) → [直接真素下界或两份余弧下界，逐对任选其一](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-choice)（在六的十二次幂附近，每个合法点对的两个端点都取得了实际真素权。）。
- [第 49 项 · 用原端点的合数表判定真素权](https://alingse.github.io/goldbach-subproblems/#proof-high-d-partner-count) → [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)（在原端点一旦满足高 d 条件，该端的真权就足以支付这一对的下界。）。
- [同一端点上，从半素数位置出发要试多少偏移](https://alingse.github.io/goldbach-subproblems/#proof-semiprime-rescue-offsets) → [第 49 项 · 从两个中央候选表中保住真素配对](https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor)（固定原端点，从粗半素数位置平移后只以恢复的不同真素数对计权。）。
- [预定步长附近，两外端可共用同一批好类](https://alingse.github.io/goldbach-subproblems/#proof-nearby-classes) → [第 30 项 · 一个邻近好目标传不回线性原权](https://alingse.github.io/goldbach-subproblems/#proof-shift-obstruction)（检验邻近目标的保证能否传回原点。）。
- [50.7 · 每个原端点可移去的有理窗口](https://alingse.github.io/goldbach-subproblems/#proof-residual-rational-windows) → [50.8 · 两个原端点只剩高导子特征的交叉项](https://alingse.github.io/goldbach-subproblems/#proof-high-conductor-cross-terms)（在平方根附近的完整单元内展开原素数幂和。）。
- [50.8 · 两个原端点只剩高导子特征的交叉项](https://alingse.github.io/goldbach-subproblems/#proof-high-conductor-cross-terms) → [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)（在每个原双低点控制剩余实部，即可达到冻结积分的门槛。）。
- [50.9 · 完整高导子层的目标行与非目标行](https://alingse.github.io/goldbach-subproblems/#proof-complete-gauss-phases) → [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)（完整高导子层使与分母互素的两素目标行逐条非负，余下的行仍须合计。）。
- [51.7 · 平方偏移中两端各自达标的成员有多少](https://alingse.github.io/goldbach-subproblems/#proof-square-progression-mean) → [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)（短块有正比例实际通过者；较长二次块有 K−o(K) 个下标两端各过线，指定中心仍可能例外。）。
- [50.7 · 每个原端点可移去的有理窗口](https://alingse.github.io/goldbach-subproblems/#proof-residual-rational-windows) → [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)（移去可估部分后，保留同一端点的有符号积分。）。
- [50.1 · 相位零带内的负部小于 M/16](https://alingse.github.io/goldbach-subproblems/#proof-zero-band) → [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)（零带内负部已控制，带外达到 −7M/16 就足够。）。
- [同一双端中央矩阵比空表低多少即可过门](https://alingse.github.io/goldbach-subproblems/#proof-central-prefix-saving) → [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)（同一点一旦取得矩阵节省，就能直接换算成真素配对权。）。
- [51.1 · 加法不进位时，两端共用单端名额](https://alingse.github.io/goldbach-subproblems/#proof-no-carry-budget) → [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)（用构型中实际成员数核算可收回的起点。）。
- [51.2 · 固定步长，两端亏损共用四次矩](https://alingse.github.io/goldbach-subproblems/#proof-paired-fourth-budget) → [51.4 · 固定模六类，在三点轨道分配相位](https://alingse.github.io/goldbach-subproblems/#proof-phase-orbit-budget)（固定同一测试集和预算，加入模类的周期性。）。
- [51.3 · 两倍平方起点在预定短窗的六次矩界](https://alingse.github.io/goldbach-subproblems/#proof-local-sixth-budget) → [51.4 · 固定模六类，在三点轨道分配相位](https://alingse.github.io/goldbach-subproblems/#proof-phase-orbit-budget)（在平方短窗用六矩预算替代四矩预算。）。
- [51.4 · 固定模六类，在三点轨道分配相位](https://alingse.github.io/goldbach-subproblems/#proof-phase-orbit-budget) → [51.6 · 在指定下端低点中，数出上端真正达标的人数](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-low-recovery)（将双低人数上界与原分母 d 比较。）。
- [51.5 · 单点能迫使余弧绝对四次矩保持多大](https://alingse.github.io/goldbach-subproblems/#proof-singleton-moment-barrier) → [50.6 · 在每个指定双低点独立下估带外净额](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)（孤点的矩估计障碍提示须直接估计有符号余项。）。

命题内容与交互树共用一份数据。更新数据后，运行 `node scripts/export_proof_tree.cjs` 生成两份图，使用 `node scripts/export_proof_tree.cjs --check` 核对是否同步。

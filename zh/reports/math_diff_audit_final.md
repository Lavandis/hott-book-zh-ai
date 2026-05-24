# HoTT Chinese Math Diff Audit

## Summary

- Source math fragments: 16945
- Chinese math fragments: 16948

| Classification | Count |
| --- | ---: |
| `exact` | 15381 |
| `whitespace_only` | 176 |
| `safe_text_translation` | 33 |
| `punctuation_or_spacing` | 291 |
| `suspicious` | 1932 |
| `broken` | 0 |

## Chapter Counts

| Chapter | Source | Chinese | exact | whitespace | safe text | punctuation | suspicious | broken |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| introduction.tex | 194 | 195 | 180 | 0 | 0 | 0 | 24 | 0 |
| preliminaries.tex | 1365 | 1365 | 1255 | 1 | 4 | 13 | 166 | 0 |
| basics.tex | 1637 | 1637 | 1242 | 0 | 4 | 265 | 225 | 0 |
| logic.tex | 811 | 811 | 775 | 0 | 2 | 0 | 64 | 0 |
| equivalences.tex | 645 | 645 | 620 | 0 | 2 | 1 | 43 | 0 |
| induction.tex | 1084 | 1085 | 1006 | 0 | 4 | 1 | 137 | 0 |
| hits.tex | 1517 | 1517 | 1422 | 0 | 6 | 4 | 154 | 0 |
| hlevels.tex | 1706 | 1706 | 1602 | 0 | 5 | 0 | 191 | 0 |
| homotopy.tex | 1968 | 1969 | 1871 | 2 | 0 | 2 | 178 | 0 |
| categories.tex | 1470 | 1470 | 1410 | 0 | 5 | 1 | 107 | 0 |
| setmath.tex | 1485 | 1485 | 1384 | 0 | 0 | 1 | 185 | 0 |
| reals.tex | 2560 | 2560 | 2141 | 173 | 1 | 3 | 402 | 0 |
| formal.tex | 503 | 503 | 473 | 0 | 0 | 0 | 56 | 0 |

## Highest Risk Chapters

- `reals.tex`: broken=0, suspicious=402
- `basics.tex`: broken=0, suspicious=225
- `hlevels.tex`: broken=0, suspicious=191
- `setmath.tex`: broken=0, suspicious=185
- `homotopy.tex`: broken=0, suspicious=178

## Highest Actionable Suspicious Chapters

- `reals.tex`: actionable_suspicious=111, total_suspicious=402
- `basics.tex`: actionable_suspicious=36, total_suspicious=225
- `hits.tex`: actionable_suspicious=20, total_suspicious=154
- `preliminaries.tex`: actionable_suspicious=18, total_suspicious=166
- `setmath.tex`: actionable_suspicious=17, total_suspicious=185

## Broken Items

- None.

## Suspicious Items

- Alignment-only suspicious items: 1677. These formulas exist elsewhere in the same chapter inventory; inspect the JSON for the full list.
- Actionable suspicious items expanded below: 255.

### introduction.tex #7

- Source line: None
- Chinese line: 21
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
\ensuremath{A}
```

### introduction.tex #35

- Source line: 103
- Chinese line: 51
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a = b$
```

Chinese:

```tex
$A$
```

### introduction.tex #42

- Source line: 103
- Chinese line: 51
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$p : a \leadsto b$
```

### introduction.tex #51

- Source line: 105
- Chinese line: 51
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A^I$
```

Chinese:

```tex
$A$
```

### introduction.tex #83

- Source line: 151
- Chinese line: 75
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\UU$
```

Chinese:

```tex
$A$
```

### introduction.tex #94

- Source line: 155
- Chinese line: 81
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$A+B$
```

### preliminaries.tex #159

- Source line: 166
- Chinese line: 72
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a:A$
```

Chinese:

```tex
$A$
```

### preliminaries.tex #160

- Source line: 166
- Chinese line: 72
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b:B$
```

Chinese:

```tex
$B$
```

### preliminaries.tex #186

- Source line: 222
- Chinese line: 98
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$f(a)$
```

Chinese:

```tex
$\Phi : B$
```

### preliminaries.tex #189

- Source line: 222
- Chinese line: 99
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Phi$
```

Chinese:

```tex
$f(a)$
```

### preliminaries.tex #278

- Source line: 297
- Chinese line: 147
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$f(x)$
```

### preliminaries.tex #281

- Source line: 297
- Chinese line: 147
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$f(x)$
```

Chinese:

```tex
$x$
```

### preliminaries.tex #330

- Source line: 345
- Chinese line: 169
- Reason: math fragment kind changed: display -> inline; structural macro set changed (missing=['defeq'], extra=[])

Source:

```tex
\[ f(x,y) \defeq \Phi\]
```

Chinese:

```tex
$x:A$
```

### preliminaries.tex #333

- Source line: 346
- Chinese line: 169
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x:A$
```

Chinese:

```tex
$\lambda$
```

### preliminaries.tex #367

- Source line: 423
- Chinese line: 209
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Fin(n)$
```

Chinese:

```tex
$n$
```

### preliminaries.tex #368

- Source line: 423
- Chinese line: 209
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Fin(m)$
```

Chinese:

```tex
$m$
```

### preliminaries.tex #369

- Source line: 423
- Chinese line: 209
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n$
```

Chinese:

```tex
$\Fin(n)$
```

### preliminaries.tex #370

- Source line: 423
- Chinese line: 209
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$m$
```

Chinese:

```tex
$\Fin(m)$
```

### preliminaries.tex #376

- Source line: 433
- Chinese line: 214
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\UU_i$
```

Chinese:

```tex
$\nat$
```

### preliminaries.tex #466

- Source line: 554
- Chinese line: 288
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$\lambda$
```

### preliminaries.tex #476

- Source line: 574
- Chinese line: 297
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a$
```

Chinese:

```tex
$\Phi$
```

### preliminaries.tex #478

- Source line: 574
- Chinese line: 297
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Phi$
```

Chinese:

```tex
$a$
```

### preliminaries.tex #799

- Source line: 1165
- Chinese line: 722
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$P(n)$
```

Chinese:

```tex
$+$
```

### preliminaries.tex #1179

- Source line: 1639
- Chinese line: 1015
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x,y:A$
```

Chinese:

```tex
$x:A$
```

### basics.tex #21

- Source line: 28
- Chinese line: 10
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$0$
```

### basics.tex #22

- Source line: 28
- Chinese line: 10
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y$
```

Chinese:

```tex
$1$
```

### basics.tex #23

- Source line: 29
- Chinese line: 10
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$0$
```

Chinese:

```tex
$x$
```

### basics.tex #24

- Source line: 29
- Chinese line: 10
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$1$
```

Chinese:

```tex
$y$
```

### basics.tex #26

- Source line: None
- Chinese line: 10
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$x$
```

### basics.tex #32

- Source line: 38
- Chinese line: 11
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$p$
```

Chinese:

```tex
$x$
```

### basics.tex #33

- Source line: 38
- Chinese line: 11
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$q$
```

Chinese:

```tex
$y$
```

### basics.tex #34

- Source line: 38
- Chinese line: 11
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$p$
```

### basics.tex #35

- Source line: 38
- Chinese line: 11
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y$
```

Chinese:

```tex
$q$
```

### basics.tex #44

- Source line: 42
- Chinese line: 11
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$t$
```

Chinese:

```tex
$H(0,t)=x$
```

### basics.tex #87

- Source line: None
- Chinese line: 16
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$k$
```

### basics.tex #153

- Source line: 203
- Chinese line: 69
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a_{n+1}$
```

Chinese:

```tex
$p$
```

### basics.tex #154

- Source line: 203
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$a_n$
```

Chinese:

```tex

```

### basics.tex #178

- Source line: None
- Chinese line: 88
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$f$
```

### basics.tex #212

- Source line: 268
- Chinese line: 105
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$p$
```

Chinese:

```tex
$\opp{p}$
```

### basics.tex #271

- Source line: 329
- Chinese line: 146
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x=z$
```

Chinese:

```tex
$z$
```

### basics.tex #276

- Source line: 330
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$q$
```

Chinese:

```tex

```

### basics.tex #353

- Source line: 441
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$A$
```

Chinese:

```tex

```

### basics.tex #440

- Source line: 595
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$r$
```

Chinese:

```tex

```

### basics.tex #458

- Source line: 610
- Chinese line: 324
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$p$
```

Chinese:

```tex
$p,q,r,s$
```

### basics.tex #461

- Source line: 610
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$s$
```

Chinese:

```tex

```

### basics.tex #520

- Source line: 716
- Chinese line: 410
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x:A$
```

Chinese:

```tex
$p:x=y$
```

### basics.tex #562

- Source line: 785
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$P(x)$
```

### basics.tex #564

- Source line: 785
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$P$
```

### basics.tex #565

- Source line: 785
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$P(x)$
```

Chinese:

```tex
$x$
```

### basics.tex #566

- Source line: 786
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$P$
```

Chinese:

```tex
$y$
```

### basics.tex #567

- Source line: 786
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$P(x)$
```

### basics.tex #568

- Source line: 786
- Chinese line: 448
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y$
```

Chinese:

```tex
$P(y)$
```

### basics.tex #583

- Source line: 793
- Chinese line: 450
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$x$
```

### basics.tex #642

- Source line: 854
- Chinese line: 486
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$(x,u)$
```

Chinese:

```tex
$u:P(x)$
```

### basics.tex #643

- Source line: 854
- Chinese line: 486
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$(y,\trans p u)$
```

Chinese:

```tex
$v:P(y)$
```

### basics.tex #1053

- Source line: 1415
- Chinese line: 852
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$p$
```

### basics.tex #1093

- Source line: 1465
- Chinese line: 883
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$w$
```

Chinese:

```tex
$r$
```

### basics.tex #1289

- Source line: 1756
- Chinese line: 1065
- Reason: structural macro set changed (missing=[], extra=['eqv'])

Source:

```tex
$\isequiv$
```

Chinese:

```tex
$\eqv AB$
```

### basics.tex #1299

- Source line: None
- Chinese line: 1095
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\idtoeqv$
```

### basics.tex #1566

- Source line: 2278
- Chinese line: 1426
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$B$
```

Chinese:

```tex
$A$
```

### logic.tex #25

- Source line: 64
- Chinese line: 29
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$B$
```

### logic.tex #122

- Source line: 169
- Chinese line: 87
- Reason: Chinese text appears outside recognized text commands

Source:

```tex
\begin{equation}\label{eq:english-ac}
  \parbox{\textwidth-2cm}{``If for all $x:X$ there exists an $a:A(x)$ such that $P(x,a)$, then there exists a function $g:\prd{x:X} A(x)$ such that for all $x:X$ we have $P(x,g(x))$'',}
\end{equation}
```

Chinese:

```tex
\begin{equation}\label{eq:english-ac}
  \parbox{\textwidth-2cm}{``如果对所有 $x:X$ 都存在一个 $a:A(x)$ 使得 $P(x,a)$，那么存在一个函数 $g:\prd{x:X} A(x)$，使得对所有 $x:X$ 都有 $P(x,g(x))$'',}
\end{equation}
```

### logic.tex #143

- Source line: 199
- Chinese line: 103
- Reason: structural macro set changed (missing=[], extra=['to'])

Source:

```tex
$\opp p$
```

Chinese:

```tex
$f(\bool):\neg\neg\bool\to\bool$
```

### logic.tex #477

- Source line: 694
- Chinese line: 391
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$B$
```

Chinese:

```tex
$X$
```

### equivalences.tex #572

- Source line: 919
- Chinese line: 647
- Reason: structural macro set changed (missing=['to'], extra=[])

Source:

```tex
$P:A\to\type$
```

Chinese:

```tex
$\type$
```

### induction.tex #24

- Source line: None
- Chinese line: 41
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\nat$
```

### induction.tex #134

- Source line: None
- Chinese line: 127
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\natp$
```

### induction.tex #213

- Source line: 270
- Chinese line: 156
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\unit$
```

Chinese:

```tex
$\emptyt$
```

### induction.tex #227

- Source line: 281
- Chinese line: 166
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\w$
```

Chinese:

```tex
$A : \type$
```

### induction.tex #272

- Source line: 311
- Chinese line: 192
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\dbl$
```

Chinese:

```tex
$f(b)$
```

### induction.tex #417

- Source line: 470
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\w$
```

Chinese:

```tex

```

### induction.tex #428

- Source line: 482
- Chinese line: 314
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\w$
```

Chinese:

```tex
$A$
```

### induction.tex #431

- Source line: 484
- Chinese line: 315
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$\w$
```

### induction.tex #445

- Source line: 502
- Chinese line: 336
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$f$
```

Chinese:

```tex
$\w$
```

### induction.tex #451

- Source line: 506
- Chinese line: 338
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\w$
```

Chinese:

```tex
$f$
```

### induction.tex #481

- Source line: 535
- Chinese line: 358
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$(W, s_W)$
```

Chinese:

```tex
$\w$
```

### induction.tex #502

- Source line: 559
- Chinese line: 375
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$e : f=g$
```

Chinese:

```tex
$2$
```

### induction.tex #1119

- Source line: 1372
- Chinese line: 869
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A:\set$
```

Chinese:

```tex
$A:\UU$
```

### hits.tex #33

- Source line: 66
- Chinese line: 75
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\base=\base$
```

Chinese:

```tex
$\Sn^1$
```

### hits.tex #87

- Source line: 159
- Chinese line: 161
- Reason: structural macro set changed (missing=['prd'], extra=[])

Source:

```tex
$\prd{x:\nat} P(x)$
```

Chinese:

```tex
$0:\nat$
```

### hits.tex #115

- Source line: 176
- Chinese line: 176
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$p:x=y$
```

Chinese:

```tex
$P(y)$
```

### hits.tex #144

- Source line: 210
- Chinese line: 210
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\base$
```

Chinese:

```tex
$\lloop$
```

### hits.tex #150

- Source line: 211
- Chinese line: 211
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\lloop$
```

Chinese:

```tex
$\base$
```

### hits.tex #226

- Source line: None
- Chinese line: 340
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$f$
```

### hits.tex #261

- Source line: 407
- Chinese line: 402
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$f=g$
```

Chinese:

```tex
$f(x)=g(x)$
```

### hits.tex #559

- Source line: 757
- Chinese line: 749
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$t'$
```

Chinese:

```tex
$t$
```

### hits.tex #562

- Source line: 757
- Chinese line: 749
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$t$
```

Chinese:

```tex
$t'$
```

### hits.tex #577

- Source line: None
- Chinese line: 769
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$n$
```

### hits.tex #655

- Source line: 947
- Chinese line: 939
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Ddiag$
```

Chinese:

```tex
$\inl$
```

### hits.tex #723

- Source line: 1035
- Chinese line: 1031
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\wedge$
```

Chinese:

```tex
$\Sn^0$
```

### hits.tex #925

- Source line: 1273
- Chinese line: 1262
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
\begin{equation*}
    A\sslash R \defeq \setof{ P:A\to\prop | P \text{ is an equivalence class of } R}.
  \end{equation*}
```

Chinese:

```tex
\begin{equation*}
    A\sslash R \defeq \setof{ P:A\to\prop | P \text{ 是 } R \text{ 的一个等价类}}.
  \end{equation*}
```

### hits.tex #1127

- Source line: 1530
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$n^{\mathrm{th}}$
```

Chinese:

```tex

```

### hits.tex #1318

- Source line: 1769
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$P$
```

Chinese:

```tex

```

### hits.tex #1472

- Source line: 2027
- Chinese line: 2014
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\cct$
```

Chinese:

```tex
$z:\Wtil$
```

### hits.tex #1553

- Source line: 2135
- Chinese line: 2123
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Sn^2$
```

Chinese:

```tex
$T^2$
```

### hits.tex #1565

- Source line: 2148
- Chinese line: 2136
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Sn^n$
```

Chinese:

```tex
$\Sn^2$
```

### hits.tex #1566

- Source line: 2148
- Chinese line: 2140
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Omega^n$
```

Chinese:

```tex
$G$
```

### hits.tex #1567

- Source line: 2152
- Chinese line: 2140
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Sn^2$
```

Chinese:

```tex
$x:G$
```

### hlevels.tex #157

- Source line: None
- Chinese line: 79
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$n$
```

### hlevels.tex #167

- Source line: 150
- Chinese line: 80
- Reason: structural macro set changed (missing=['sm'], extra=[])

Source:

```tex
$\sm{x : A} B(x)$
```

Chinese:

```tex
$A$
```

### hlevels.tex #196

- Source line: 165
- Chinese line: 86
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x,y:A$
```

Chinese:

```tex
$n$
```

### hlevels.tex #477

- Source line: 457
- Chinese line: 242
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n$
```

Chinese:

```tex
$0$
```

### hlevels.tex #970

- Source line: 1096
- Chinese line: 703
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b$
```

Chinese:

```tex
$n\ge 0$
```

### hlevels.tex #1123

- Source line: 1269
- Chinese line: 818
- Reason: structural macro set changed (missing=['to'], extra=[])

Source:

```tex
$g_a : P(a) \to Q(f(a))$
```

Chinese:

```tex
$f$
```

### hlevels.tex #1156

- Source line: 1292
- Chinese line: 835
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$(b,v)$
```

Chinese:

```tex
$v:Q(b)$
```

### hlevels.tex #1668

- Source line: 1997
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\LEM{n,m}$
```

Chinese:

```tex

```

### hlevels.tex #1683

- Source line: 2009
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\choice{n,m}$
```

Chinese:

```tex

```

### hlevels.tex #1777

- Source line: 2108
- Chinese line: 1391
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Gamma$
```

Chinese:

```tex
$x$
```

### homotopy.tex #145

- Source line: None
- Chinese line: 98
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$n$
```

### homotopy.tex #149

- Source line: 203
- Chinese line: 98
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n$
```

Chinese:

```tex
$\Z$
```

### homotopy.tex #150

- Source line: 204
- Chinese line: 98
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Sn^n$
```

Chinese:

```tex
$\Z_{m}$
```

### homotopy.tex #151

- Source line: 204
- Chinese line: 98
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Z$
```

Chinese:

```tex
$m$
```

### homotopy.tex #152

- Source line: 205
- Chinese line: 104
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\Z_{m}$
```

Chinese:

```tex
$\infty$
```

### homotopy.tex #155

- Source line: 214
- Chinese line: 106
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\infty$
```

Chinese:

```tex
$2$
```

### homotopy.tex #447

- Source line: 738
- Chinese line: 501
- Reason: structural macro set changed (missing=['sm'], extra=[])

Source:

```tex
$\sm{x:\Sn^1} \code(x)$
```

Chinese:

```tex
$D$
```

### homotopy.tex #450

- Source line: 739
- Chinese line: 501
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$D$
```

Chinese:

```tex
$d$
```

### homotopy.tex #648

- Source line: 1024
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$f$
```

Chinese:

```tex

```

### homotopy.tex #1020

- Source line: None
- Chinese line: 1289
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\ell$
```

### homotopy.tex #1331

- Source line: 1932
- Chinese line: 1624
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n>0$
```

Chinese:

```tex
$n=0$
```

### homotopy.tex #1561

- Source line: 2202
- Chinese line: 1891
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n>0$
```

Chinese:

```tex
$n=0$
```

### categories.tex #770

- Source line: None
- Chinese line: 654
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$A$
```

### categories.tex #917

- Source line: 1277
- Chinese line: 757
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\mathsf{Str}_{(P,H)}(X)$
```

Chinese:

```tex
$X$
```

### categories.tex #1099

- Source line: 1421
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$b$
```

Chinese:

```tex

```

### setmath.tex #127

- Source line: 240
- Chinese line: 165
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x:C_f$
```

Chinese:

```tex
$b:B$
```

### setmath.tex #209

- Source line: 365
- Chinese line: 244
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
\[ A\sslash R \defeq \setof{ P:A\to\prop | P \text{ is an equivalence class of } R}. \]
```

Chinese:

```tex
\[ A\sslash R \defeq \setof{ P:A\to\prop | P \text{ 是 } R \text{ 的一个等价类}}. \]
```

### setmath.tex #503

- Source line: 901
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$b$
```

Chinese:

```tex

```

### setmath.tex #550

- Source line: 955
- Chinese line: 679
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b:A$
```

Chinese:

```tex
$k_1$
```

### setmath.tex #551

- Source line: 955
- Chinese line: 682
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$l:b<a$
```

Chinese:

```tex
$A$
```

### setmath.tex #569

- Source line: 983
- Chinese line: 694
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n:\nat$
```

Chinese:

```tex
$k\le n$
```

### setmath.tex #837

- Source line: 1220
- Chinese line: 809
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$B<A$
```

Chinese:

```tex
$a:A$
```

### setmath.tex #883

- Source line: None
- Chinese line: 824
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\eqr$
```

### setmath.tex #1082

- Source line: 1491
- Chinese line: 939
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$h(f(a))$
```

Chinese:

```tex
$a:A$
```

### setmath.tex #1083

- Source line: 1491
- Chinese line: 939
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$h(g(b))$
```

Chinese:

```tex
$b:B$
```

### setmath.tex #1084

- Source line: 1491
- Chinese line: 939
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a:A$
```

Chinese:

```tex
$h(f(a))$
```

### setmath.tex #1085

- Source line: 1491
- Chinese line: 939
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b:B$
```

Chinese:

```tex
$h(g(b))$
```

### setmath.tex #1123

- Source line: 1546
- Chinese line: 981
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\UU$
```

Chinese:

```tex
$v,w:V$
```

### setmath.tex #1223

- Source line: 1631
- Chinese line: 1042
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$C(a)$
```

Chinese:

```tex
$x\in a$
```

### setmath.tex #1225

- Source line: 1631
- Chinese line: 1042
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x\in a$
```

Chinese:

```tex
$C(a)$
```

### setmath.tex #1275

- Source line: 1676
- Chinese line: 1070
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$C(a)$
```

Chinese:

```tex
$x\in a$
```

### setmath.tex #1277

- Source line: 1676
- Chinese line: 1070
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x\in a$
```

Chinese:

```tex
$C(a)$
```

### reals.tex #3

- Source line: 50
- Chinese line: 16
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n/2^k$
```

Chinese:

```tex
$\Q$
```

### reals.tex #4

- Source line: 53
- Chinese line: 16
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\pi$
```

Chinese:

```tex
$\Q$
```

### reals.tex #5

- Source line: None
- Chinese line: 16
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Q$
```

### reals.tex #6

- Source line: None
- Chinese line: 17
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Q$
```

### reals.tex #9

- Source line: None
- Chinese line: 20
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Z$
```

### reals.tex #11

- Source line: None
- Chinese line: 22
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Z$
```

### reals.tex #12

- Source line: None
- Chinese line: 22
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Q$
```

### reals.tex #88

- Source line: None
- Chinese line: 181
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$x$
```

### reals.tex #95

- Source line: 270
- Chinese line: 181
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$[a,b]$
```

Chinese:

```tex
$L_x(a)$
```

### reals.tex #96

- Source line: 270
- Chinese line: 181
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$[c,d]$
```

Chinese:

```tex
$U_x(b)$
```

### reals.tex #99

- Source line: 270
- Chinese line: 186
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y$
```

Chinese:

```tex
$(\RD, 0, 1, {+}, {-}, {\cdot})$
```

### reals.tex #100

- Source line: 271
- Chinese line: 186
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$q$
```

Chinese:

```tex
$\leq$
```

### reals.tex #101

- Source line: 271
- Chinese line: 186
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$[a,b] \cdot [c,d]$
```

Chinese:

```tex
$<$
```

### reals.tex #102

- Source line: 272
- Chinese line: 188
- Reason: math fragment kind changed: inline -> env:align*; structural macro set changed (missing=[], extra=['defeq'])

Source:

```tex
$[a,b]$
```

Chinese:

```tex
\begin{align*}
 (x \leq y) &\ \defeq \ \fall{q : \Q} L_x(q) \Rightarrow L_y(q), \\
 (x < y) &\ \defeq \ \exis{q : \Q} U_x(q) \land L_y(q).
\end{align*}
```

### reals.tex #103

- Source line: 272
- Chinese line: 194
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L_x(a)$
```

Chinese:

```tex
$x : \RD$
```

### reals.tex #104

- Source line: 272
- Chinese line: 194
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$U_x(b)$
```

Chinese:

```tex
$q : \Q$
```

### reals.tex #105

- Source line: 272
- Chinese line: 194
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$L_x(q) \Leftrightarrow (q < x)$
```

### reals.tex #106

- Source line: 277
- Chinese line: 194
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$(\RD, 0, 1, {+}, {-}, {\cdot})$
```

Chinese:

```tex
$U_x(q)
 \Leftrightarrow (x < q)$
```

### reals.tex #107

- Source line: 278
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\leq$
```

Chinese:

```tex
$L_x(q)$
```

### reals.tex #108

- Source line: 278
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$<$
```

Chinese:

```tex
$r > q$
```

### reals.tex #109

- Source line: 280
- Chinese line: 199
- Reason: math fragment kind changed: env:align* -> inline; structural macro set changed (missing=['defeq'], extra=[])

Source:

```tex
\begin{align*}
  (x \leq y) &\ \defeq \ \fall{q : \Q} L_x(q) \Rightarrow L_y(q), \\
  (x < y)    &\ \defeq \ \exis{q : \Q} U_x(q) \land L_y(q).
\end{align*}
```

Chinese:

```tex
$L_x(r)$
```

### reals.tex #110

- Source line: 286
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x : \RD$
```

Chinese:

```tex
$U_q(r)$
```

### reals.tex #111

- Source line: 286
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$q : \Q$
```

Chinese:

```tex
$q < x$
```

### reals.tex #112

- Source line: 286
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L_x(q) \Leftrightarrow (q < x)$
```

Chinese:

```tex
$q < x$
```

### reals.tex #113

- Source line: 286
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$U_x(q)
  \Leftrightarrow (x < q)$
```

Chinese:

```tex
$r : \Q$
```

### reals.tex #114

- Source line: 291
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L_x(q)$
```

Chinese:

```tex
$U_q(r)$
```

### reals.tex #117

- Source line: 292
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$U_q(r)$
```

Chinese:

```tex
$L_x$
```

### reals.tex #118

- Source line: 292
- Chinese line: 199
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$q < x$
```

Chinese:

```tex
$L_x(q)$
```

### reals.tex #119

- Source line: 292
- Chinese line: 203
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$q < x$
```

Chinese:

```tex
$<$
```

### reals.tex #120

- Source line: 292
- Chinese line: 204
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$r : \Q$
```

Chinese:

```tex
$\leq$
```

### reals.tex #121

- Source line: 293
- Chinese line: 206
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$U_q(r)$
```

Chinese:

```tex
$<$
```

### reals.tex #122

- Source line: 293
- Chinese line: 207
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L_x(r)$
```

Chinese:

```tex
$\leq$
```

### reals.tex #123

- Source line: 293
- Chinese line: 207
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L_x(q)$
```

Chinese:

```tex
$<$
```

### reals.tex #228

- Source line: 500
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$x : \Qp \to \RD$
```

Chinese:

```tex

```

### reals.tex #314

- Source line: None
- Chinese line: 497
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Omega$
```

### reals.tex #328

- Source line: 653
- Chinese line: 521
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y :
  \RD$
```

Chinese:

```tex
$\RD$
```

### reals.tex #368

- Source line: 740
- Chinese line: 583
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\RC$
```

Chinese:

```tex
$\close\epsilon$
```

### reals.tex #511

- Source line: 856
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$b$
```

Chinese:

```tex

```

### reals.tex #519

- Source line: 860
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$a$
```

Chinese:

```tex

```

### reals.tex #526

- Source line: 865
- Chinese line: 713
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a$
```

Chinese:

```tex
$x$
```

### reals.tex #527

- Source line: 865
- Chinese line: 713
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b$
```

Chinese:

```tex
$y$
```

### reals.tex #528

- Source line: 865
- Chinese line: 713
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$a,b$
```

### reals.tex #703

- Source line: 1019
- Chinese line: 868
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$u, v : \RC$
```

Chinese:

```tex
$f$
```

### reals.tex #1372

- Source line: 1755
- Chinese line: 1572
- Reason: structural macro set changed (missing=[], extra=['to'])

Source:

```tex
$F$
```

Chinese:

```tex
$x : \Qp \to \RC$
```

### reals.tex #1373

- Source line: 1756
- Chinese line: 1573
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\lim$
```

Chinese:

```tex
$\rclim(x)$
```

### reals.tex #1422

- Source line: 1834
- Chinese line: 1669
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$n$
```

Chinese:

```tex
$n
 : \N$
```

### reals.tex #1542

- Source line: 2087
- Chinese line: 1914
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x_\eta < \eta +
  x_\eta$
```

Chinese:

```tex
$x_\epsilon < \eta +
 x_\eta$
```

### reals.tex #1735

- Source line: 2415
- Chinese line: 2230
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x$
```

Chinese:

```tex
$(a,b)$
```

### reals.tex #1789

- Source line: 2486
- Chinese line: 2294
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$<$
```

### reals.tex #1790

- Source line: 2486
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$R$
```

Chinese:

```tex

```

### reals.tex #1795

- Source line: 2488
- Chinese line: 2296
- Reason: structural macro set changed (missing=[], extra=['to'])

Source:

```tex
$\UU'$
```

Chinese:

```tex
$\NO\to\prop$
```

### reals.tex #1846

- Source line: 2526
- Chinese line: 2336
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x<y^R$
```

Chinese:

```tex
$x^L<y$
```

### reals.tex #1951

- Source line: 2620
- Chinese line: 2429
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$z^L$
```

Chinese:

```tex
$x^L < z < x^R$
```

### reals.tex #1953

- Source line: 2620
- Chinese line: 2430
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x^{L'}$
```

Chinese:

```tex
$z^L$
```

### reals.tex #1959

- Source line: 2621
- Chinese line: 2431
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x^{R'}$
```

Chinese:

```tex
$z^R$
```

### reals.tex #1964

- Source line: 2626
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\NO$
```

Chinese:

```tex

```

### reals.tex #1969

- Source line: 2627
- Chinese line: 2437
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x<z^R$
```

Chinese:

```tex
$x^L<z$
```

### reals.tex #1989

- Source line: None
- Chinese line: 2453
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\xi$
```

### reals.tex #2016

- Source line: 2660
- Chinese line: 2470
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b$
```

Chinese:

```tex
$a$
```

### reals.tex #2031

- Source line: 2664
- Chinese line: 2474
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b$
```

Chinese:

```tex
$a$
```

### reals.tex #2042

- Source line: 2666
- Chinese line: 2476
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$b$
```

Chinese:

```tex
$a$
```

### reals.tex #2059

- Source line: 2677
- Chinese line: 2486
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$f$
```

Chinese:

```tex
$x$
```

### reals.tex #2072

- Source line: 2682
- Chinese line: 2492
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$P(x^L)$
```

Chinese:

```tex
$L$
```

### reals.tex #2073

- Source line: 2682
- Chinese line: 2492
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$P(x^R)$
```

Chinese:

```tex
$R$
```

### reals.tex #2074

- Source line: 2683
- Chinese line: 2492
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$P(x^L)$
```

### reals.tex #2075

- Source line: 2683
- Chinese line: 2492
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$P(x^R)$
```

### reals.tex #2089

- Source line: 2696
- Chinese line: 2505
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x^L <x$
```

Chinese:

```tex
$L$
```

### reals.tex #2090

- Source line: 2696
- Chinese line: 2505
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x<x^R$
```

Chinese:

```tex
$R$
```

### reals.tex #2091

- Source line: 2696
- Chinese line: 2505
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$x^L <x$
```

### reals.tex #2092

- Source line: 2696
- Chinese line: 2505
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$x<x^R$
```

### reals.tex #2105

- Source line: 2703
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\NO$
```

Chinese:

```tex

```

### reals.tex #2117

- Source line: 2705
- Chinese line: 2514
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$\le$
```

### reals.tex #2118

- Source line: 2705
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$R$
```

Chinese:

```tex

```

### reals.tex #2123

- Source line: 2713
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$\NO$
```

Chinese:

```tex

```

### reals.tex #2146

- Source line: 2735
- Chinese line: 2544
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x<y^R$
```

Chinese:

```tex
$x^L<y$
```

### reals.tex #2151

- Source line: 2735
- Chinese line: 2544
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$R$
```

### reals.tex #2153

- Source line: 2735
- Chinese line: 2544
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$L,R$
```

### reals.tex #2156

- Source line: 2735
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$L$
```

Chinese:

```tex

```

### reals.tex #2157

- Source line: 2735
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$R$
```

Chinese:

```tex

```

### reals.tex #2163

- Source line: None
- Chinese line: 2545
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$L,R$
```

### reals.tex #2166

- Source line: 2736
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$L$
```

Chinese:

```tex

```

### reals.tex #2167

- Source line: 2736
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$R$
```

Chinese:

```tex

```

### reals.tex #2173

- Source line: None
- Chinese line: 2546
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$L,R$
```

### reals.tex #2176

- Source line: 2737
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$L$
```

Chinese:

```tex

```

### reals.tex #2177

- Source line: 2737
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$R$
```

Chinese:

```tex

```

### reals.tex #2201

- Source line: None
- Chinese line: 2567
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$L,R$
```

### reals.tex #2203

- Source line: 2758
- Chinese line: 2568
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$L,R$
```

### reals.tex #2206

- Source line: 2759
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$L$
```

Chinese:

```tex

```

### reals.tex #2210

- Source line: 2760
- Chinese line: 2568
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\RR$
```

Chinese:

```tex
$-x$
```

### reals.tex #2212

- Source line: 2760
- Chinese line: 2569
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\LL$
```

Chinese:

```tex
$\RR$
```

### reals.tex #2222

- Source line: 2764
- Chinese line: 2573
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x < y^R$
```

Chinese:

```tex
$x^L<y$
```

### reals.tex #2254

- Source line: 2800
- Chinese line: 2609
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\preceq$
```

Chinese:

```tex
$x,y$
```

### reals.tex #2257

- Source line: 2800
- Chinese line: 2609
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x,y$
```

Chinese:

```tex
$\preceq$
```

### reals.tex #2258

- Source line: 2801
- Chinese line: 2609
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$A$
```

Chinese:

```tex
$\prec$
```

### reals.tex #2287

- Source line: 2826
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$L$
```

Chinese:

```tex

```

### reals.tex #2298

- Source line: 2833
- Chinese line: None
- Reason: formula is missing from the Chinese normalized math inventory

Source:

```tex
$A'$
```

Chinese:

```tex

```

### reals.tex #2323

- Source line: 2851
- Chinese line: 2660
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$x^L<x$
```

### reals.tex #2324

- Source line: 2851
- Chinese line: 2660
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$x<x^R$
```

### reals.tex #2325

- Source line: 2851
- Chinese line: 2660
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$x^L<x$
```

Chinese:

```tex
$y^L<y^R$
```

### reals.tex #2368

- Source line: 2880
- Chinese line: 2689
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y^L<z$
```

Chinese:

```tex
$L$
```

### reals.tex #2369

- Source line: 2880
- Chinese line: 2689
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y<z^R$
```

Chinese:

```tex
$R$
```

### reals.tex #2370

- Source line: 2880
- Chinese line: 2689
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$y^L<z$
```

### reals.tex #2398

- Source line: 2890
- Chinese line: 2699
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y^L<z$
```

Chinese:

```tex
$L$
```

### reals.tex #2399

- Source line: 2890
- Chinese line: 2699
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y<z^R$
```

Chinese:

```tex
$R$
```

### reals.tex #2400

- Source line: 2890
- Chinese line: 2699
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$y^L<z$
```

### reals.tex #2401

- Source line: 2890
- Chinese line: 2699
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$y<z^R$
```

### reals.tex #2569

- Source line: 2969
- Chinese line: 2778
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y^L<z$
```

Chinese:

```tex
$L$
```

### reals.tex #2570

- Source line: 2969
- Chinese line: 2778
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$y<z^R$
```

Chinese:

```tex
$R$
```

### reals.tex #2571

- Source line: 2969
- Chinese line: 2778
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$L$
```

Chinese:

```tex
$y^L<z$
```

### reals.tex #2572

- Source line: 2969
- Chinese line: 2778
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$R$
```

Chinese:

```tex
$y<z^R$
```

### reals.tex #2617

- Source line: None
- Chinese line: 2845
- Reason: formula is extra in the Chinese normalized math inventory

Source:

```tex

```

Chinese:

```tex
$\Sigma$
```

### formal.tex #200

- Source line: 318
- Chinese line: 232
- Reason: structural macro set changed (missing=['sm'], extra=[])

Source:

```tex
$\sm{x:A} B$
```

Chinese:

```tex
$A:\UU_n$
```

### formal.tex #229

- Source line: 353
- Chinese line: 260
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$\inr(a)$
```

Chinese:

```tex
$\inl(a)$
```

### formal.tex #295

- Source line: 437
- Chinese line: 334
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$a:A$
```

Chinese:

```tex
$\refl a$
```

### formal.tex #401

- Source line: 749
- Chinese line: 610
- Reason: math content changed beyond whitespace/text/punctuation heuristics

Source:

```tex
$C$
```

Chinese:

```tex
$g$
```


### Alignment-Only Representatives

### introduction.tex #10

- Source line: 45
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$A$
```

Chinese:

```tex

```

### introduction.tex #37

- Source line: None
- Chinese line: 51
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$a = b$
```

### preliminaries.tex #65

- Source line: None
- Chinese line: 32
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$f(x)=x^2$
```

### preliminaries.tex #67

- Source line: 80
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$f(x)=x^2$
```

Chinese:

```tex

```

### basics.tex #37

- Source line: None
- Chinese line: 11
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$s\in[0,1]$
```

### basics.tex #40

- Source line: 40
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$s\in [0,1]$
```

Chinese:

```tex

```

### logic.tex #23

- Source line: None
- Chinese line: 29
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$A$
```

### logic.tex #27

- Source line: 64
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$B$
```

Chinese:

```tex

```

### equivalences.tex #63

- Source line: 94
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$f$
```

Chinese:

```tex

```

### equivalences.tex #66

- Source line: None
- Chinese line: 62
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$f$
```

### induction.tex #17

- Source line: None
- Chinese line: 34
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$A$
```

### induction.tex #19

- Source line: 46
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$A$
```

Chinese:

```tex

```

### hits.tex #31

- Source line: None
- Chinese line: 66
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$\base=\base$
```

### hits.tex #36

- Source line: 75
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$\Sn^1$
```

Chinese:

```tex

```

### hlevels.tex #29

- Source line: None
- Chinese line: 14
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$n \geq -2$
```

### hlevels.tex #31

- Source line: 33
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$n \geq -2$
```

Chinese:

```tex

```

### homotopy.tex #11

- Source line: 114
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$2$
```

Chinese:

```tex

```

### homotopy.tex #19

- Source line: None
- Chinese line: 42
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$X$
```

### categories.tex #9

- Source line: 20
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$\mathsf{iso}(x,y)$
```

Chinese:

```tex

```

### categories.tex #12

- Source line: None
- Chinese line: 6
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$\mathsf{iso}(x,y)$
```

### setmath.tex #13

- Source line: 57
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$\sm{a:A}B(a)$
```

Chinese:

```tex

```

### setmath.tex #16

- Source line: None
- Chinese line: 31
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$\sm{a:A}B(a)$
```

### reals.tex #7

- Source line: None
- Chinese line: 20
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$n/2^k$
```

### reals.tex #8

- Source line: None
- Chinese line: 20
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$\pi$
```

### formal.tex #20

- Source line: None
- Chinese line: 41
- Reason: sequence alignment left this Chinese formula unpaired, but it exists elsewhere in the source chapter

Source:

```tex

```

Chinese:

```tex
$A$
```

### formal.tex #22

- Source line: 63
- Chinese line: None
- Reason: sequence alignment left this source formula unpaired, but it exists elsewhere in the Chinese chapter

Source:

```tex
$A$
```

Chinese:

```tex

```


## Top Priority Suggestions

- No automatically broken formula pair remains after this audit run.
- Manually inspect high-risk `suspicious` items, starting with highest risk chapters above.
- Treat `safe_text_translation` as low risk unless the translated prose inside `\text{...}` changes mathematical meaning.

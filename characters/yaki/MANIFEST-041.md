# Yaki 素材交接清单 04.1（质检复核）

- 基准 commit：bd676e5360b2d79ef88745a7c15c680d76d5d408（feat/eidoma-yaki-ag 头，物化 24 份原件）
- main 头（建分支时）：203fde8c5aa362cc3ef9f0949e828bcfd2b86129；main 上无 characters/yaki/，本清单为新增
- 复核日期：2027-01-01
- 总数：24 份 = 3 份已确认原图 + 21 份 A–G v1 待审。全部 RGB、无 alpha 通道。
- 本清单只登记版本与 SHA-256，不含图片；缺图按实际标缺，不重画、不改选版。

## 一、已确认原图（3，仓库 originals/）

| 角色 | 本地源文件 | 尺寸 | SHA-256 |
|---|---|---|---|
| final 原图 | source-yaki-final.webp | 284x403 | 51afcafa0da0a16d4259ece7b599b900aeabb8ac05a5f51c8385ae489220fe60 |
| 原 D 四视图 | source-yaki-four-view.webp（仓库内为 yaki-four-view.png，PNG 正确标注） | 1579x996 | 82d3e99a6c1c6f57f903d0488ec4e5a037dc2b7452115e5f71769d0f7a69a7d8 |
| overlay 原图 | source-yaki-overlay.webp | 2224x1406 | a9c9614a3956460bf4ff8b3475e44378631615e8438b0c985047f5b55df1aacb |

## 二、A–G v1 待审（21，仓库 review-v1/，未定版）

### A / B / C / G
| 项 | 文件 | 尺寸 | SHA-256 |
|---|---|---|---|
| A 特写 | yaki-A-closeup68-v1.webp | 1000x1500 | 7ae5026998e0859e057a586b4f5db2bff4ed38c3a7ee374f617c067d31c0bb65 |
| B 证件 | yaki-B-id-passport-v1.webp | 1050x1470 | 75b6cb531493de4400550499587eadd67d054258ce68d0ab9b5b8ef4182d3125 |
| C 主图（白底） | yaki-C-master-v1.webp | 1408x1760 RGB 无 alpha | 06cfce3ca84813910ae7ed511f38dd2203fd6535f2c982b6a13425a81daf6b99 |
| G 全身 3/4 | yaki-G-fullbody-34-v1.webp | 1152x2048 | 73438e7e5a59f4615de9b6edc8be1eb54384c20646875a6ac9682a77f1287f08 |

**透明 C：缺。** 现有 C 为白底 RGB，无可验的真透明原件，不以白底冒充透明版。

### D 待审（与原 D 区分）
| 项 | 文件 | 尺寸 | SHA-256 |
|---|---|---|---|
| D 四视图 v1 待审 | yaki-D-four-view-v1.webp | 2224x1406 | e0617e38fe4590a2b4ffabfd5749ebee2edeb034ed30ea4df7f30d409035e191 |
| D overlay QA v1 | yaki-D-overlay-qa-v1.webp | 700x560 | 6be72f60c5f5d1c595eebca583a1635d9fd6275dccd4a78a54b2397d4ab3c009 |

原 D = source-yaki-four-view（已确认）；待审 D = yaki-D-four-view-v1，两者不是同一文件，不得互换引用。

### E 头部七角度（顺序固定）
| 序 | 文件 | 尺寸 | SHA-256 |
|---|---|---|---|
| 01 front | yaki-E-01-front-v1.webp | 1000x1000 | e0b16596610ce3f27eabe7b61e7284fa844f246c220548df70502e697eaa739e |
| 02 left-3/4 | yaki-E-02-left-three-quarter-v1.webp | 1000x1000 | 88a36cf7b33fe5c76143fca6684587319dff5b4420158281d1bce11125f25eb1 |
| 03 left-side | yaki-E-03-left-side-v1.webp | 1000x1000 | 9a6863a686c9f479cc93144588279ec62667c78ddbc8bb8704b323aa76576fc3 |
| 04 back | yaki-E-04-back-v1.webp | 1000x1000 | df7fd682d6f5812afac8363bff542b3027a001fb01560480b2f0d580d7b058e9 |
| 05 right-3/4 | yaki-E-05-right-three-quarter-v1.webp | 1000x1000 | 9ff2789078a9579ba011125ef3033d006e9e1120ddc144f31561ba5bfd0b4513 |
| 06 right-side | yaki-E-06-right-side-v1.webp | 1000x1000 | 8e4c17d181a94e3bf058ee190b9ddc07e8eb7a4a6972444e6a8d810b3d79a1a9 |
| 07 high-angle | yaki-E-07-high-angle-front-v1.webp | 1000x1000 | b9be0a63d1d1d5f83c4eecd34b5b8842cc40614819c7e7a8a809591a0578713f |
| contact | yaki-E-head-seven-angles-v1.webp | 2000x1000 | 78621fd2559692a35fabb4f9c9407b15b7948fa1037641c712181e2c0ac85710 |

### F 六表情（顺序固定）
| 序 | 文件 | 尺寸 | SHA-256 |
|---|---|---|---|
| 01 normal | yaki-F-01-normal-v1.webp | 1000x1000 | de97ce81a1e136ddc05f83cba0b79a0f7b621d720b74ad6bede5eb84043dbcd9 |
| 02 happy | yaki-F-02-happy-v1.webp | 1000x1000 | 888347fab9ae5783b88ca177e996e37668fe0648bb9c0a187975b34c9f34b630 |
| 03 focused | yaki-F-03-focused-v1.webp | 1000x1000 | 9f734901bb29ebb0c53902c8af74e2de399076b20427c30f70c6763974b24093 |
| 04 relaxed | yaki-F-04-relaxed-v1.webp | 1000x1000 | 2cb8d68b7427b08a1a3ad7a589d64d66c13bb4375aa0ded98f97f31004d03892 |
| 05 thinking | yaki-F-05-thinking-v1.webp | 1000x1000 | 2f1e0168d4c48d4f09191fd2286dc4aa06e4b9554c0d3b082e47f23a672481f9 |
| 06 alert | yaki-F-06-alert-v1.webp | 1000x1000 | b24d6f5c6d06231ddc54d9dd958049d99fb3a7cadf1d4138b92953bb78e3848f |
| contact | yaki-F-six-expressions-contact-v1.webp | 1800x1200 | d68bf4e293afd633892e53775bb804f12f9c930cf65e53ffdf8130729b805287 |

## 三、质检结论
- 24 份 SHA-256 与本地 SHA256SUMS-yaki.txt 实算一致。
- 原 D 与待审 D 已区分；E 顺序 01–07、F 顺序 01–06 如上锁定。
- 透明 C 无可验原件，标缺；全部素材 RGB 无 alpha。
- A–G v1 为待审版，未定版；定版前不改选版、不重画批准图。

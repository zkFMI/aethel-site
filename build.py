"""Build the zero-base bilingual, dependency-free Aethel site for GitHub Pages.

python3 build.py  ->  public/  (English at /, Japanese at /ja/)
"""
from pathlib import Path
from html import escape
import os
import shutil

ROOT = Path(__file__).parent
OUT = ROOT / 'public'
BASE = (os.environ.get('SITE_URL') or 'https://aethel.fi').rstrip('/')
ZK = 'https://zkfmi.com/'
AEMETH = 'https://aemeth.fi/'
REPO = 'https://github.com/zkFMI/aethel'
POC = REPO + '/blob/main/docs/ENTERPRISE_POC_JA.md'
PLAUSIBLE = '''<!-- Privacy-friendly analytics by Plausible -->
<script async src="https://plausible.io/js/pa-PfZZhyeW5Asd-o0Xc-qIY.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>'''

MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true">'
        '<rect class="b" x="2" y="18" width="4" height="10" rx="1"/><rect class="b" x="8" y="13" width="4" height="15" rx="1"/>'
        '<rect class="b" x="14" y="8" width="4" height="20" rx="1"/><rect class="k" x="22" y="4" width="8" height="24" rx="2"/></svg>')


def wm():
    return f'<span class="wm">{MARK}aethel</span>'


COPY = {
 'en': {
  'title': 'Aethel — Programmable Payment-Stream Receivables',
  'description': 'Aethel turns a bilaterally signed payment schedule into an institutional receivable where independent underwriters, guarantors, liquidity providers, and servicers act under cryptographically scoped authority—settling across pluggable rails without holding cash.',
  'nav': [('roles', 'Roles'), ('lifecycle', 'Lifecycle'), ('rails', 'Settlement Rails'), ('pilot', 'Pilot')],
  'eyebrow': 'Aethel · Programmable Payment-Stream Receivables', 'by': 'by æmeth',
  'h1': 'The payment stream is the receivable.',
  'lede': 'Aethel turns a bilaterally signed payment schedule into an institutional receivable where independent underwriters, guarantors, liquidity providers, and servicers act under cryptographically scoped authority—settling across pluggable rails without Aethel ever holding cash.',
  'cta': 'Explore Settlement Rails', 'cta2': 'Institutional PoC',
  'side_b': 'Built for structured credit, supply-chain finance, and PSP receivable teams.',
  'side': 'Neither a lender nor a marketplace. Aethel is the deterministic state machine that regulated providers plug into—with strict cryptographic separation of authority and zero cash custody.',
  'hero_note': ['Zero Cash Custody', 'Scoped Multi-Party Authority', '3 Pluggable Settlement Rails', 'Hybrid Post-Quantum Ready'],
  'dg': {
   's1_lbl': '01 · SIGNED PAYMENT STREAM', 's1_sub': 'Obligor + Creditor · Versioned',
   'ticks': ['M+1', 'M+2', 'M+3', 'M+4', 'M+5', 'M+6'],
   's1_tag': 'Bilateral signature · Duplicate-protected', 's1_note': 'Attested schedule & immutable version history',
   's2_lbl': '02 · SCOPED RECEIVABLE', 's2_sub': 'Independent Provider Authority',
   's2_items': [
    ('Credit Underwriting', 'Time-boxed approval · Single version', 'Underwriter', 'blue'),
    ('Confidential Guarantee', 'External facility · Amount sealed', 'Guarantor', 'amber'),
    ('Competing Liquidity', 'Executable quote · Principal-capped', 'Funder', 'teal'),
   ],
   's3_lbl': '03 · VERIFIED RAIL SETTLEMENT',
   's3_top': 'Pluggable Settlement Rail', 's3_top_sub': 'EVM USDC · zkFMI · Attested',
   's3_mid': 'Cryptographic Witness Verified', 's3_mid_sub': 'State advances only on rail finality',
   's3_ok': 'Paid → Closed cleanly', 's3_def': 'Default → Bound Guarantee Claim',
   'cap': 'Aethel records commercial state transitions and digests. Cash, collateral, and KYB stay exclusively with their authoritative systems.',
  },
  'dg_list': [
   ('Signed Payment Stream', 'Obligor and creditor sign a versioned schedule; stream attestation prevents stale or duplicate financing.'),
   ('Scoped Multi-Provider Receivable', 'Credit underwriting, confidential guarantee cover, and competing funding quotes each bind to one exact receivable context.'),
   ('Verified Rail Settlement', 'Issuance, collections, and default claims finalize only against verified witnesses from EVM USDC/EURC, zkFMI, or an attested core ledger.'),
  ],

  'roles_eb': 'Unbundled Authority', 'roles_h2': 'Five institutional roles. Zero authority bleed.',
  'roles_p': 'Each participant holds narrowly scoped cryptographic signing authority. One institution may assume multiple roles, each granted, rotated, or revoked independently—enforced by the state machine, never by convention.',
  'roles': [
   ('01', 'Stream Attestation', 'Confirms bilateral schedule authenticity and version continuity; blocks duplicate registration of the same underlying obligation.', 'blue'),
   ('02', 'Credit Underwriting', 'Binds a time-boxed credit decision strictly to a single receivable version and series policy; expired or rotated keys are rejected.', 'blue'),
   ('03', 'Confidential Guarantee', 'Commits external credit cover backed by a verified rail facility—optionally hiding cover amounts behind cryptographic commitments.', 'amber'),
   ('04', 'Competing Liquidity', 'Submits executable funding quotes strictly capped by remaining principal; prevents over-issuance and unverified supply.', 'teal'),
   ('05', 'Servicing & Collection', 'Records payment evidence, delinquency, cure, or default attestation idempotently so retries apply exactly once.', 'teal'),
  ],
  'sor_title': 'Where Data Lives',
  'sor_body': 'Aethel stores only commercial state transitions and cryptographic digests. Legal KYB identity remains with the credential issuer; guarantee capacity and cash remain exclusively on the settlement rail.',

  'life_eb': 'Deterministic Lifecycle', 'life_h2': 'Five stages. Every invalid transition is refused.',
  'life_p': 'Identical inputs always yield identical state. No stage advances without its required cryptographic witness.',
  'stages': [
   ('01 · Register', 'Attest & Admit', 'Verify bilateral signatures and admit the stream under an active series policy.', 'Refuses stale versions or duplicate obligations.'),
   ('02 · Underwrite', 'Assess & Cover', 'Attach time-boxed credit approval and, where required by policy, committed guarantee cover.', 'Refuses expired decisions or wrong-capability signatures.'),
   ('03 · Issue', 'Fund & Witness', 'Match executable funding quotes and advance to Issued only upon verified rail settlement.', 'Refuses finality before witness or supply above principal.'),
   ('04 · Service', 'Collect & Track', 'Apply payment evidence, delinquency, or cure actions with strict idempotency.', 'Refuses duplicate settlement receipts or unauthorized servicing.'),
   ('05 · Resolve', 'Close or Claim', 'Close cleanly upon full payment, or bind verified default evidence to a rail guarantee claim.', 'Refuses claims lacking default attestation or unauthorized release.'),
  ],

  'rail_eb': 'Settlement Rails', 'rail_h2': 'One receivable book. Three pluggable settlement rails.',
  'rail_p': 'The core state machine depends on no specific blockchain or payment network. Deployments connect through two clean boundary ports—Settlement Witness and Qualification Verification.',
  'rails': [
   ('Non-Custodial EVM Stablecoin Rail', 'Immediate Commercial Deployment · USDC / EURC', 'Settles issuance, collections, and multilateral offsets directly between institutional vaults on Ethereum, Avalanche, and Base via zkFMI’s immutable Zero-TVL StablecoinNettingRouter.sol (EIP-3009, EIP-712, ERC-1271 Safe, multi-RPC finalized verification, and snapshot crash reconciliation).', 'Explore EVM Stablecoin Rail on zkfmi.com', ZK + 'stablecoin-rail.html', 'amber'),
   ('zkFMI Confidential L1 Rail', 'Full Privacy & Post-Quantum FMI', 'Settles via proof-carrying zkPI instructions on DeFMI, confidential guarantee holds on DeCCP, and unlinkable post-quantum qualification via DeKYX (Ed25519 + ML-DSA-65).', 'Explore zkFMI Architecture', ZK + 'architecture.html', 'blue'),
   ('Attested Institutional Ledger Rail', 'Existing Core Banking / ERP', 'Settles against operator-signed payment and hold attestations on conventional banking or custodial ledgers—with zero blockchain dependency.', 'View Rail Specification on GitHub', REPO, 'teal'),
  ],
  'ports': [
   ('Settlement Witness Port', 'Verifies that external guarantee or funding backing is live and that the submitted proof settles this exact issuance, collection, or claim.'),
   ('Qualification Verification Port', 'Verifies scope-bound institutional eligibility—either via DeKYX post-quantum presentations or issuer-signed statements—without storing raw KYB records.'),
  ],

  'pilot_eb': 'Institutional PoC', 'pilot_h2': 'Evaluate with separated role keys and adversarial refusal tests.',
  'pilot_p': 'Validate authority boundaries, idempotent servicing, and settlement finality on your chosen rail before any production integration.',
  'steps': [
   ('01 · Separate Keys & Policy', 'Assign independent signing keys per role (underwriter, guarantor, funder, servicer) and define series eligibility and cover policies.'),
   ('02 · Verify Refusal Invariants', 'Exercise full issuance-to-resolution alongside adversarial cases: expired credit decisions, missing guarantees, rotated keys, and replayed receipts.'),
   ('03 · Connect Target Rail', 'Run testnet vault settlement on EVM USDC/EURC, a local zkFMI L1 environment, or your signed attested banking adapter.'),
  ],
  'pilot_a': '60-Day Pilot on zkfmi.com', 'pilot_b': 'PoC Runbook (GitHub)', 'pilot_c': 'Source Repository',
  'gate_h3': 'Governance, Custody & Pre-Production Audit Gate',
  'gate_p': 'Released as open-source Rust and Solidity with no protocol token and zero custody of client funds or signing keys. Production routing of live client capital is strictly gated on independent third-party smart-contract and cryptographic audits, HSM key-management integration, and jurisdiction-specific legal finality sign-off. All 60-day institutional pilots execute exclusively on anonymized historical datasets and non-custodial testnet vaults with zero live capital exposure.',

  'f_tag': 'Programmable payment-stream receivables.',
  'f_note': 'Aethel is developed by',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': 'Aethel — プログラム可能な支払ストリーム債権',
  'description': 'Aethel は両当事者が署名した支払スケジュールを機関向け債権へ変換し、独立した与信審査・秘匿保証・資金供給・回収管理の各事業者が限定権限で連携、Aethel 自身は資金を保有せず外部レールで決済します。',
  'nav': [('roles', '役割分離'), ('lifecycle', 'ライフサイクル'), ('rails', '決済レール'), ('pilot', '実証導入')],
  'eyebrow': 'Aethel · 支払ストリーム債権基盤', 'by': 'æmeth 開発',
  'h1': '支払ストリームが、そのままプログラム可能な債権になる。',
  'lede': 'Aethel は、両当事者が署名した支払スケジュールを機関向け債権へと変換します。独立した与信審査者・保証者・資金供給者・回収管理者がそれぞれ限定された暗号権限で関与し、Aethel 自身は資金を一切保有せず、差し替え可能な決済レール上で確定します。',
  'cta': '決済レールを見る', 'cta2': '共同実証（PoC）',
  'side_b': 'ストラクチャードクレジット、サプライチェーン金融、PSP 債権運用のために。',
  'side': '貸し手でもマーケットプレイスでもありません。Aethel は、各規制事業者が自社の権限鍵で接続し、権利義務の状態遷移と監査証跡を厳格に管理する状態機械です。',
  'hero_note': ['非カストディ（資金不保持）', '暗号学的な権限分離', '3 系統の決済レール対応', 'ハイブリッド耐量子対応'],
  'dg': {
   's1_lbl': '01 · 署名済み支払ストリーム', 's1_sub': '債務者＋債権者 · 版管理',
   'ticks': ['M+1', 'M+2', 'M+3', 'M+4', 'M+5', 'M+6'],
   's1_tag': '双方署名 · 二重登録を防止', 's1_note': '支払予定の認証と不変の版履歴',
   's2_lbl': '02 · 権限分離された債権', 's2_sub': '独立した事業者の限定署名',
   's2_items': [
    ('与信審査', '期限付き承認 · 単一の版へ束縛', '与信審査者', 'blue'),
    ('秘匿保証', '外部保証枠 · 金額は秘匿可能', '保証者', 'amber'),
    ('競争的資金供給', '実行可能見積 · 残存元本上限', '資金供給者', 'teal'),
   ],
   's3_lbl': '03 · 検証済みレール決済',
   's3_top': '差し替え可能な決済レール', 's3_top_sub': 'EVM USDC · zkFMI · 銀行',
   's3_mid': '決済証跡の暗号検証', 's3_mid_sub': 'レールの確定を待って状態遷移',
   's3_ok': '完済 → 正常終了', 's3_def': '不履行 → 保証請求へ束縛',
   'cap': 'Aethel は債権の権利義務状態とダイジェストのみを管理します。資金・担保・KYB 本人情報は各正本システムにとどまります。',
  },
  'dg_list': [
   ('署名済み支払ストリーム', '債務者と債権者が版管理された支払スケジュールに署名し、認証により旧版流用や二重資金化を防ぎます。'),
   ('権限分離された債権', '与信審査・秘匿保証・資金供給見積が、それぞれ独立した事業者の署名で単一の債権文脈へ厳密に束縛されます。'),
   ('検証済みレール決済', '発行・回収・不履行請求は、EVM USDC/EURC・zkFMI・銀行 attested レールの検証済み証跡を受けてのみ確定します。'),
  ],

  'roles_eb': '役割の分離', 'roles_h2': '五つの役割。権限の越境を状態機械で遮断。',
  'roles_p': '各事業者は狭く限定された暗号署名権限のみを持ちます。一社が複数役割を担う場合も権限ごとに独立して付与・鍵更新・失効でき、運用慣習ではなく状態遷移ルールで強制されます。',
  'roles': [
   ('01', 'ストリーム認証', '双方署名と版の連続性を確認し、同一支払義務の別 ID による二重登録を遮断します。', 'blue'),
   ('02', '与信審査', '期限付きの与信承認を単一の債権版とシリーズ方針に束縛し、期限切れや退役鍵による署名を拒否します。', 'blue'),
   ('03', '秘匿保証', '外部レールの保証枠を裏付けとして保証を確約し、必要に応じて保証額をコミットメントで秘匿します。', 'amber'),
   ('04', '競争的資金供給', '残存元本を上限とする実行可能な資金供給見積を受け付け、超過発行や未検証の供給を防ぎます。', 'teal'),
   ('05', '回収管理', '入金証跡・延滞・解消・不履行証明を冪等に記録し、再送要求が二度反映されないことを保証します。', 'teal'),
  ],
  'sor_title': '正本データの所在',
  'sor_body': 'Aethel が保持するのは商業上の状態遷移と暗号ダイジェストのみです。法的 KYB 本人情報は資格発行者にとどまり、保証枠と資金は決済レール側が唯一の正本として管理します。',

  'life_eb': '決定的ライフサイクル', 'life_h2': '五つの段階。不正な遷移はすべて拒否する。',
  'life_p': '同じ入力からは必ず同じ状態が導かれます。必要な暗号証跡を欠く遷移はどの段階でも受け付けません。',
  'stages': [
   ('01 · 登録', '認証とシリーズ受入', '双方署名を確認し、有効なシリーズ方針のもとで支払ストリームを受理します。', '旧版の流用や同一債務の二重登録を拒否。'),
   ('02 · 与信・保証', '承認と保証確約', '期限内の与信承認と、方針が要求する場合は裏付けのある保証確約を付与します。', '期限切れ判断や権限外の署名を拒否。'),
   ('03 · 発行', '資金供給と証跡確認', '実行可能な資金供給見積を確定し、決済レールの検証済み証跡を得て発行状態へ進みます。', '証跡前の確定や元本超過発行を拒否。'),
   ('04 · 回収管理', '入金と状態追跡', '支払証跡・延滞・解消を厳格な冪等性のもとで記録します。', '同一決済結果の二重反映や権限外操作を拒否。'),
   ('05 · 結了', '完済または保証請求', '完済で正常終了し、不履行時は検証済み証明を保証請求へ束縛してレール側で処理します。', '不履行証明なき請求や無権限解放を拒否。'),
  ],

  'rail_eb': '決済レール', 'rail_h2': '一つの債権簿。三系統の決済レールに対応。',
  'rail_p': 'Aethel の中核状態機械は特定のブロックチェーンや決済網に依存しません。「決済証跡ポート」と「資格確認ポート」の 2 つの境界を通じて導入環境ごとに選択できます。',
  'rails': [
   ('非カストディ EVM ステーブルコインレール', '即時商業導入 · USDC / EURC', 'zkFMI の不変・Zero-TVL ルーター StablecoinNettingRouter.sol を通じ、Ethereum・Avalanche・Base 上の機関 Vault 間で発行・回収・多者間相殺を直接決済（EIP-3009 / EIP-712 / ERC-1271 Safe、マルチ RPC finalized 検証、クラッシュ復旧照合つき）。', 'zkfmi.com で EVM ステーブルコインレールを見る', ZK + 'ja/stablecoin-rail.html', 'amber'),
   ('zkFMI 秘匿 L1 レール', '完全秘匿・耐量子 FMI', 'DeFMI 上の zkPI 決済指図、DeCCP の秘匿保証留保、DeKYX の非連結・耐量子資格提示によりエンドツーエンドで秘匿決済（Ed25519 + ML-DSA-65）。', 'zkFMI アーキテクチャを見る', ZK + 'ja/architecture.html', 'blue'),
   ('銀行・基幹向け Attested レール', '既存勘定系・ERP 連携', '既存銀行台帳やカストディアンが出力する署名付き留保・決済記録を証跡として決済。ブロックチェーン非依存で導入可能。', 'GitHub で仕様を見る', REPO, 'teal'),
  ],
  'ports': [
   ('決済証跡ポート', '外部保証・資金供給の裏付けが有効であること、および提出証跡が当該の発行・回収・請求を正確に決済したかを検証します。'),
   ('資格確認ポート', '生の KYB 本人情報を保持せず、DeKYX の耐量子提示または発行者署名表明により用途限定の適格性を検証します。'),
  ],

  'pilot_eb': '企業向け共同実証', 'pilot_h2': '役割別の独立鍵と不正遷移テストで境界を検証する。',
  'pilot_p': '本番接続の前に、権限分離・冪等な回収処理・選択した決済レールとのファイナリティ連携を実データ構成で検証できます。',
  'steps': [
   ('01 · 役割別鍵と方針の定義', '与信・保証・資金供給・回収管理ごとに独立した署名鍵を割り当て、シリーズ適格性と保証必須条件を設定します。'),
   ('02 · 正常系と拒否系の検証', '発行から完済・保証請求までを通しで確認し、期限切れ承認・保証欠落・退役鍵・二重反映が確実に拒否されることを検証します。'),
   ('03 · 対象レールとの接続', 'EVM テストネット Vault（USDC/EURC）、zkFMI ローカル L1、または既存の署名付き勘定系アダプタと接続します。'),
  ],
  'pilot_a': 'zkfmi.com の 60 日パイロット', 'pilot_b': '企業向け PoC ガイド（GitHub）', 'pilot_c': 'ソースリポジトリ',
  'gate_h3': 'ガバナンス・非カストディ原則・本番監査ゲート',
  'gate_p': '本ソフトウェア群は独自トークンを持たず、顧客資金および署名鍵を一切預からない非カストディ型のオープンソース（Rust / Solidity）として公開されています。実資金を用いた本番稼働にあたっては、独立第三者機関によるスマートコントラクト監査および暗号監査、HSM 鍵管理連携、ならびに各法域における決済ファイナリティの法的確認を必須ゲートとしています。60 日間の共同実証（パイロット）はすべて匿名化済みの過去取引データおよびテストネット上の非カストディ Vault のみで実施され、実資金リスクは一切発生しません。',

  'f_tag': 'プログラム可能な支払ストリーム債権基盤。',
  'f_note': 'Aethel の開発元:',
  'skip': '本文へ移動', 'lang': 'EN', 'lang_href': '../', 'lang_code': 'en', 'navlabel': 'メイン',
 },
}


def diagram(d):
    g = d['dg']
    W, H = 1160, 392
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{escape(g["cap"])}">']
    # Panel 1: Signed Payment Stream
    o.append('<rect class="panel" x="0" y="0" width="336" height="324" rx="14"/>')
    o.append(f'<text class="t-lbl" x="24" y="34">{escape(g["s1_lbl"])}</text>')
    o.append(f'<text class="t-id" x="24" y="58">{escape(g["s1_sub"])}</text>')
    heights = [46, 60, 42, 74, 56, 68]
    base = 208
    o.append(f'<path class="axis" d="M24 {base} H312"/>')
    for i, (h, t) in enumerate(zip(heights, g['ticks'])):
        x = 34 + i * 46
        o.append(f'<rect class="bar" x="{x}" y="{base - h}" width="28" height="{h}" rx="3"/>')
        o.append(f'<text class="tick" x="{x + 14}" y="{base + 18}" text-anchor="middle">{escape(t)}</text>')
    o.append('<rect class="tag" x="24" y="244" width="288" height="26" rx="6"/>')
    o.append(f'<text class="tag-t" x="36" y="261">{escape(g["s1_tag"])}</text>')
    o.append(f'<text class="t-mute" x="24" y="298">{escape(g["s1_note"])}</text>')
    # Arrow 1
    o.append('<path class="arrow" d="M344 162 H390 m-8 -6 l8 6 l-8 6"/>')
    # Panel 2: Scoped Multi-Provider Receivable
    o.append('<rect class="panel" x="402" y="0" width="380" height="324" rx="14"/>')
    o.append(f'<text class="t-lbl" x="426" y="34">{escape(g["s2_lbl"])}</text>')
    o.append(f'<text class="t-id" x="426" y="58">{escape(g["s2_sub"])}</text>')
    for i, (name, sub, who, cls) in enumerate(g['s2_items']):
        y = 84 + i * 74
        o.append(f'<rect class="att-{cls}" x="426" y="{y}" width="332" height="60" rx="9"/>')
        o.append(f'<circle class="c-{cls}" cx="446" cy="{y + 30}" r="5"/>')
        o.append(f'<text class="t-ttl" x="462" y="{y + 24}" style="font-size:14px">{escape(name)}</text>')
        o.append(f'<text class="t-sm" x="462" y="{y + 44}">{escape(sub)}</text>')
        o.append(f'<text class="sig" x="746" y="{y + 24}" text-anchor="end">{escape(who)}</text>')
    # Arrow 2
    o.append('<path class="arrow" d="M790 162 H836 m-8 -6 l8 6 l-8 6"/>')
    # Panel 3: Verified Rail Settlement
    o.append('<rect class="panel" x="848" y="0" width="312" height="324" rx="14"/>')
    o.append(f'<text class="t-lbl" x="872" y="34">{escape(g["s3_lbl"])}</text>')
    o.append('<rect class="card" x="872" y="56" width="264" height="62" rx="8"/>')
    o.append('<path class="seal" d="M888 87 l8 -12 h20 l8 12 l-8 12 h-20 z"/>')
    o.append(f'<text class="t-ttl" x="928" y="82" style="font-size:13.5px">{escape(g["s3_top"])}</text>')
    o.append(f'<text class="t-sm" x="928" y="102">{escape(g["s3_top_sub"])}</text>')
    o.append('<path class="arrow-teal" d="M1004 122 V140 m-6 -8 l6 8 l6 -8"/>')
    o.append('<rect class="card" x="872" y="146" width="264" height="62" rx="8"/>')
    o.append('<circle class="c-teal" cx="898" cy="177" r="6"/>')
    o.append(f'<text class="t-ttl" x="928" y="172" style="font-size:13.5px">{escape(g["s3_mid"])}</text>')
    o.append(f'<text class="t-sm" x="928" y="192">{escape(g["s3_mid_sub"])}</text>')
    o.append('<path class="axis" d="M872 232 H1136"/>')
    o.append('<circle class="c-teal" cx="882" cy="264" r="4.5"/>')
    o.append(f'<text class="t-sm" x="896" y="268">{escape(g["s3_ok"])}</text>')
    o.append('<circle class="c-red" cx="882" cy="292" r="4.5"/>')
    o.append(f'<text class="t-sm" x="896" y="296">{escape(g["s3_def"])}</text>')
    # Bottom caption
    o.append(f'<path class="axis" d="M0 350 H{W}" stroke-dasharray="2 4"/>')
    o.append(f'<text class="t-mute" x="0" y="380">{escape(g["cap"])}</text>')
    o.append('</svg>')
    return ''.join(o)


def render(lang):
    d = COPY[lang]
    ja = lang == 'ja'
    p = '../' if ja else './'
    path = '/ja/' if ja else '/'
    zk = ZK + ('ja/' if ja else '')
    aemeth = AEMETH + ('ja/' if ja else '')
    nav = ''.join(f'<a href="#{k}">{escape(v)}</a>' for k, v in d['nav'])
    hero_note = ''.join(f'<span>{escape(s)}</span>' for s in d['hero_note'])
    dg_list = ''.join(f'<li><span class="kicker">0{i}</span><b>{escape(t)}</b><p>{escape(b)}</p></li>' for i, (t, b) in enumerate(d['dg_list'], 1))
    roles = ''.join(f'<article class="cardx {cls}"><span class="num">{n}</span><h3>{escape(t)}</h3><p>{escape(b)}</p></article>' for n, t, b, cls in d['roles'])
    stages = ''.join(
        f'<li><span class="num">{escape(n)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
        f'<div class="ref">{escape(ref)}</div></li>'
        for n, t, b, ref in d['stages'])
    rails = ''.join(
        f'<article class="cardx {cls}"><span class="kicker">{escape(sub)}</span><h3>{escape(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(link)} <span class="arr">↗</span></a></article>'
        for t, sub, b, link, href, cls in d['rails'])
    ports = ''.join(f'<div class="port"><b>{escape(n)}</b><p>{escape(q)}</p></div>' for n, q in d['ports'])
    steps = ''.join(f'<article class="cardx"><h3>{escape(t)}</h3><p>{escape(b)}</p></article>' for t, b in d['steps'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(d['title'])}</title>
<meta name="description" content="{escape(d['description'])}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" hreflang="en" href="{BASE}/">
<link rel="alternate" hreflang="ja" href="{BASE}/ja/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:title" content="{escape(d['title'])}">
<meta property="og:description" content="{escape(d['description'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f8fa">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css">
{PLAUSIBLE}
</head>
<body>
<a class="skip" href="#main">{escape(d['skip'])}</a>
<header class="top"><div class="wrap">
<a href="{p}" aria-label="Aethel home">{wm()}</a>
<nav aria-label="{escape(d['navlabel'])}">{nav}</nav>
<a class="lang" lang="{d['lang_code']}" hreflang="{d['lang_code']}" href="{d['lang_href']}">{escape(d['lang'])}</a>
</div></header>

<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-grid">
<div>
<p class="eyebrow">{escape(d['eyebrow'])} <span class="by">· <a href="{aemeth}">{escape(d['by'])}</a></span></p>
<h1>{escape(d['h1'])}</h1>
<p class="lede">{escape(d['lede'])}</p>
<div class="actions"><a class="btn primary" href="#rails">{escape(d['cta'])} <span class="arr">↓</span></a><a class="btn" href="#pilot">{escape(d['cta2'])} <span class="arr">↓</span></a></div>
</div>
<div class="hero-side"><b>{escape(d['side_b'])}</b>{escape(d['side'])}</div>
</div>
<div class="diagram">{diagram(d)}</div>
<ol class="diagram-list">{dg_list}</ol>
<p class="hero-note">{hero_note}</p>
</div></section>

<section class="section" id="roles"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['roles_eb'])}</p><div><h2>{escape(d['roles_h2'])}</h2><p>{escape(d['roles_p'])}</p></div></div>
<div class="roles-grid">{roles}</div>
<div class="sor-strip"><b>{escape(d['sor_title'])}</b><p>{escape(d['sor_body'])}</p></div>
</div></section>

<section class="section night" id="lifecycle"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['life_eb'])}</p><div><h2>{escape(d['life_h2'])}</h2><p>{escape(d['life_p'])}</p></div></div>
<ol class="stages">{stages}</ol>
</div></section>

<section class="section" id="rails"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['rail_eb'])}</p><div><h2>{escape(d['rail_h2'])}</h2><p>{escape(d['rail_p'])}</p></div></div>
<div class="rails">{rails}</div>
<div class="ports">{ports}</div>
</div></section>

<section class="section bg-2" id="pilot"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pilot_eb'])}</p><div><h2>{escape(d['pilot_h2'])}</h2><p>{escape(d['pilot_p'])}</p></div></div>
<div class="cards">{steps}</div>
<div class="actions pilot-actions"><a class="btn primary" href="{zk}pilot.html">{escape(d['pilot_a'])} <span class="arr">↗</span></a><a class="btn" href="{POC}">{escape(d['pilot_b'])} <span class="arr">↗</span></a><a class="btn" href="{REPO}">{escape(d['pilot_c'])} <span class="arr">↗</span></a></div>
<div class="gate"><h3>{escape(d['gate_h3'])}</h3><p>{escape(d['gate_p'])}</p></div>
</div></section>
</main>

<footer><div class="wrap">
<div><a href="{p}" aria-label="Aethel home">{wm()}</a><p class="tag">{escape(d['f_tag'])}</p></div>
<p class="note">{escape(d['f_note'])} <a href="{aemeth}">æmeth (Aemeth)</a> · <a href="{zk}">zkFMI</a>.</p>
<div class="end"><span>© 2026 Aethel · æmeth</span><a href="{aemeth}">aemeth.fi</a><a href="{zk}">zkfmi.com</a><a href="{REPO}">GitHub</a></div>
</div></footer>
</body>
</html>
'''


def favicon():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2743c9"/>'
            '<rect x="12" y="38" width="7" height="16" rx="1.5" fill="#fff" opacity=".7"/><rect x="22" y="30" width="7" height="24" rx="1.5" fill="#fff" opacity=".85"/>'
            '<rect x="32" y="20" width="7" height="34" rx="1.5" fill="#fff"/><rect x="43" y="10" width="11" height="44" rx="3" fill="#fff"/></svg>')


if __name__ == '__main__':
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'ja').mkdir(parents=True)
    (OUT / 'index.html').write_text(render('en'))
    (OUT / 'ja' / 'index.html').write_text(render('ja'))
    shutil.copytree(ROOT / 'static', OUT, dirs_exist_ok=True)
    (OUT / 'favicon.svg').write_text(favicon())
    (OUT / '.nojekyll').touch()
    (OUT / 'version.txt').write_text(os.environ.get('GITHUB_SHA', 'local-preview') + '\n')
    (OUT / '404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found — Aethel</title><link rel="stylesheet" href="' + BASE + '/style.css">' + PLAUSIBLE + '<main class="wrap" style="padding:6rem 0"><h1>Page not found</h1><p><a class="btn" href="' + BASE + '/">Return to Aethel</a></p></main></html>')
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + BASE + '/sitemap.xml\n')
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.w3.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + BASE + q + '</loc></url>' for q in ('/', '/ja/')) + '</urlset>')
    print('Built Aethel zero-base English and Japanese pages → public/')

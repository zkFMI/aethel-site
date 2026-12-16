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


def phr(s):
    return escape(s).replace('||', '<br>').replace('|', '<wbr>').replace('~', '&nbsp;')


COPY = {
 'en': {
  'title': 'Aethel · Payment-Stream Receivables & Risk Structuring',
  'description': 'Aethel models signed payment streams with accrued/paid tracking, fractional units, configurable loss layers, credit guarantees, and transfer handoffs without holding cash.',
  'nav': [('roles', 'Structuring'), ('lifecycle', 'Lifecycle'), ('rails', 'Markets & Rails'), ('pilot', 'Pilot')],
  'eyebrow': 'Aethel · Payment-Stream Receivables', 'by': 'by æmeth',
  'h1': 'Turn signed payment streams into structured receivables.',
  'lede': 'Aethel tracks accrued and paid stream states, models fractional units and configurable loss layers, and verifies credit, guarantee, and funding evidence without holding cash.',
  'cta': 'Markets & Settlement', 'cta2': 'Run a Pilot',
  'side_b': 'Potential uses: B2B contracts, payroll obligations, leases, and subscriptions.',
  'side': 'Model fractional units, configurable loss layers (first loss, pari passu, excess), and optional guarantee backing across separately authorized providers.',
  'hero_note': ['Signed Payment Streams', 'Units & Loss Layers', 'Transfer Handoffs', 'No Protocol Token'],
  'dg': {
   's1_lbl': '01 · SIGNED PAYMENT STREAM', 's1_sub': 'Potential uses · B2B · Payroll · B2C',
   's1_from': 'Payer', 's1_to': 'Payee', 's1_wave': 'Accrued & paid amounts · t₀ → T',
   's1_tag': 'Versioned state · Replay checks',
   's1_note': 'Signed state updates & event commitments',
   's2_lbl': '02 · RECEIVABLE STRUCTURING', 's2_sub': 'Configurable units & selectable loss layers',
   's2_items': [
    ('Excess', 'Coverage above prior loss layers', 'Optional layer', 'teal'),
    ('Pari Passu', 'Equal-ranking loss allocation', 'Optional layer', 'blue'),
    ('First Loss', 'Initial loss absorption layer', 'Optional layer', 'amber'),
   ],
   's2_note': 'Capped fractional units (TokenSeries) · Optional guarantee backing',
   's3_lbl': '03 · TRANSFERS & SERVICING',
   's3_top': 'Transfer Handoff', 's3_top_sub': 'Bilateral · QOMM · OCLOB · External',
   's3_mid': 'Installment Check', 's3_mid_sub': 'Verify payment & settlement evidence',
   's3_ok': 'Redemption met → Burn request', 's3_def': 'Attested default → Guarantee claim',
   'cap': 'Aethel models fractional receivable units, optional loss layers, and guarantee commitments. External ledgers and venues execute asset transfers and trades.',
  },
  'dg_list': [
   ('Signed Payment Stream', 'An authorized stream attestor signs versioned accrued and paid states across potential B2B, payroll, or B2C contracts.'),
   ('Receivable Structuring', 'Configure capped fractional units, selectable loss layers (first loss, pari passu, excess), and optional credit guarantees.'),
   ('Transfers & Servicing', 'Hand off secondary transfers to external venues, reconcile installment payments, and validate guarantee claims on attested defaults.'),
  ],

  'roles_eb': 'Structuring & Capabilities', 'roles_h2': 'Five operational stages supported by six separately authorized capabilities.',
  'roles_p': 'Scoped provider keys separate stream attestation, credit assessment, guarantees, funding quotes, servicing, and credential issuance.',
  'roles': [
   ('01', 'Stream Attestation', 'An authorized StreamAttestor signs versioned stream states; Aethel rejects duplicate IDs within the book.', 'blue'),
   ('02', 'Credit Assessment', 'CreditAssessors attach time-limited signed decisions bound to one receivable context.', 'blue'),
   ('03', 'Loss Layers & Cover', 'Configures optional FirstLoss, PariPassu, or Excess layers with Guarantor facility backing.', 'amber'),
   ('04', 'Units & Funding', 'Defines capped fractional TokenSeries, emits SupplyIntents to external ledgers, and verifies funding quotes.', 'teal'),
   ('05', 'Transfers & Servicing', 'Validates transfer restrictions and venue handoffs, reconciles installments, and records attested defaults.', 'teal'),
  ],
  'sor_title': 'Record Boundaries',
  'sor_body': 'Aethel records receivable state, provider decisions, guarantees, and servicing evidence. Selected rails hold authoritative balances and title; qualification providers retain identity records.',

  'life_eb': 'Receivable Lifecycle', 'life_h2': 'Five stages from signed stream to redemption or claim.',
  'life_p': 'Each transition verifies required provider signatures, bounds, and rail receipts.',
  'stages': [
   ('01', 'Register Stream', 'Record attestor-signed accrued and paid stream state.', 'Rejects duplicate IDs in book.'),
   ('02', 'Structure Risk', 'Attach credit decision, loss layer, and guarantee cover.', 'Rejects expired or revoked keys.'),
   ('03', 'Authorize Units', 'Verify funding quote and emit capped mint SupplyIntents.', 'Rejects mints above cap.'),
   ('04', 'Circulate & Service', 'Hand off venue transfers and reconcile installments.', 'Checks transfer restrictions.'),
   ('05', 'Redeem or Claim', 'Emit burn requests on payoff, or full-cover guarantee claims.', 'Requires verified rail evidence.'),
  ],

  'rail_eb': 'Markets & Settlement', 'rail_h2': 'Decoupled from trading venues and settlement rails.',
  'rail_p': 'Aethel connects to external venues and settlement rails through explicit host ports.',
  'rails': [
   ('zkFMI Host & Venues', 'DeFMI · DeCCP · Distribution Handoff', 'The DeFMI host verifies receivable issuance and full\u2011cover guarantee settlements; distribution hands off to bilateral, QOMM, OCLOB, or external venues.', 'zkFMI Technology', ZK + 'technology.html', 'blue'),
   ('USDC & EURC EVM Adapter', 'Separate DeCCP Adapter', 'DeCCP provides a separate EVM stablecoin settlement adapter; connecting it to Aethel advances and repayments requires application integration.', 'EVM adapter on zkfmi.com', ZK + '#netting', 'amber'),
   ('Attested Bank & ERP Rail', 'Operator-Signed Evidence', 'The attested rail verifies operator-signed reservation and settlement evidence; bank and ERP connectors are deployment-specific.', 'Integration Spec (GitHub)', REPO, 'teal'),
  ],
  'ports': [
   ('SettlementRail Port', 'Verifies guarantee backing and settlement receipts for issuance, release, and guarantee claims.'),
   ('QualificationPort', 'Checks scoped eligibility via DeKYX or issuer-signed statements without storing legal names in Aethel.'),
  ],

  'pilot_eb': 'Run a Pilot', 'pilot_h2': 'Evaluate stream structuring and ports in a controlled sandbox.',
  'pilot_p': 'Test role separation, loss layers, supply caps, and rail adapters with synthetic data.',
  'steps': [
   ('01 · Structure a Stream', 'Register a test stream with fractional units, selectable loss layers, and optional guarantees.'),
   ('02 · Verify Guardrails', 'Run issuance, installment checks, and transfer handoffs; confirm invalid transitions fail.'),
   ('03 · Connect Test Rail', 'Evaluate with the DeFMI host, attested test rail, or a custom application adapter.'),
  ],
  'pilot_a': 'Explore zkFMI Pilots', 'pilot_b': 'Pilot Guide (GitHub)', 'pilot_c': 'View Source on GitHub',
  'gate_h3': 'Research Status & Audits',
  'gate_p': 'Research software for controlled evaluation; do not use real assets. Independent production-security audits are pending, and live deployment requires legal and operational review.',

  'f_tag': 'Programmable payment-stream receivables & risk structuring.',
  'f_note': 'Aethel is built by',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': 'Aethel · 継続支払ストリーム債権とリスク構造化基盤',
  'description': 'Aethel（エーテル）は、署名済み支払ストリームの発生額・支払済額を管理し、小口化・損失負担区分・信用保証・二次譲渡申請の検証に対応するオープンソース基盤です。',
  'nav': [('roles', '構造化と役割'), ('lifecycle', 'ライフサイクル'), ('rails', '市場と決済'), ('pilot', 'パイロット')],
  'eyebrow': 'Aethel · ストリーム債権・リスク構造化基盤', 'by': 'æmeth 開発',
  'h1': '継続支払ストリームを、||構造化できる|債権へ。',
  'lede': '発生額と|支払済額を|版管理し、|小口単位・|選択可能な|損失階層・|与信/保証/資金供給の|証跡検証に対応。|B2B・給与・B2C~などへの|応用を想定しています。',
  'cta': '市場と決済を見る', 'cta2': 'パイロット導入',
  'side_b': '想定用途：|B2B~契約、|給与債務、|リース、|サブスクリプション。',
  'side': '小口債権単位、選択可能な損失区分（第一損失・同順位・超過損失）、任意の信用保証を独立した専門機関間で構造化します。',
  'hero_note': ['署名済み支払ストリーム', '小口単位・損失区分', '二次譲渡引き渡し', '独自トークン不要'],
  'dg': {
   's1_lbl': '01 · 署名済み支払ストリーム', 's1_sub': '想定用途 · B2B・給与・B2C',
   's1_from': '支払側', 's1_to': '受取側', 's1_wave': '発生額・支払済額の推移 · t₀ → T',
   's1_tag': '状態の版管理・再利用防止',
   's1_note': '署名付き状態更新とイベント履歴の検証',
   's2_lbl': '02 · 債権の小口化・リスク構造化', 's2_sub': '小口単位と選択可能な損失負担区分を設定',
   's2_items': [
    ('超過損失層（Excess）', '先行損失を超える部分の負担区分', '任意区分', 'teal'),
    ('同順位層（Pari Passu）', '同順位で損失を負担する区分', '任意区分', 'blue'),
    ('第一損失層（First Loss）', '初期損失を吸収する負担区分', '任意区分', 'amber'),
   ],
   's2_note': '発行上限付き小口単位（TokenSeries）· 任意の保証枠',
   's3_lbl': '03 · 譲渡・回収管理',
   's3_top': '譲渡申請・市場引き渡し', 's3_top_sub': '相対 · QOMM · OCLOB · 外部市場',
   's3_mid': '入金記録の照合', 's3_mid_sub': '入金・決済の証跡を検証',
   's3_ok': '償還条件成立 → 消却申請', 's3_def': '不履行認定 → 保証請求',
   'cap': 'Aethel は小口債権単位、任意の損失階層、保証契約を管理します。資産移転と売買の執行は、接続先の台帳・市場が担います。',
  },
  'dg_list': [
   ('署名済み支払ストリーム', '権限を持つストリーム証明者が発生額・支払済額に署名し、B2B・給与・B2C 等の継続支払いを版管理します。'),
   ('債権の小口化・リスク構造化', '発行上限付きの小口単位、選択可能な損失区分（第一損失・同順位・超過損失）、任意の保証枠を設定します。'),
   ('譲渡・回収管理', '外部市場への譲渡引き渡し、返済回ごとの入金照合、証跡に基づく不履行認定と保証請求を検証します。'),
  ],

  'roles_eb': '構造化と権限分離', 'roles_h2': '役割別に|権限を付与された|事業者が担う、|5~つの|業務工程。',
  'roles_p': '6 種類の権限（ストリーム証明・与信・保証・資金供給・回収・資格発行）を署名鍵で分離します。',
  'roles': [
   ('01', 'ストリーム|証明', '権限を持つ StreamAttestor が版管理された状態に署名。同一台帳内の重複 ID を拒否します。', 'blue'),
   ('02', '与信|審査', 'CreditAssessor が対象債権に紐づく有効期限つきの与信判断に署名します。', 'blue'),
   ('03', '損失区分・|保証', '任意の第一損失・同順位・超過損失区分と、Guarantor の保証枠を設定します。', 'amber'),
   ('04', '小口発行・|資金供給', '上限付き TokenSeries を定義し、外部台帳向け SupplyIntent 生成と資金見積を検証します。', 'teal'),
   ('05', '譲渡・|回収管理', '譲渡制限と市場引き渡し、返済回ごとの入金照合、証跡に基づく不履行認定を管理します。', 'teal'),
  ],
  'sor_title': '記録と資産の境界',
  'sor_body': 'Aethel は債権状態、事業者の判断、保証、発行・回収証跡を記録します。資産残高と権利の正本は決済基盤が、本人確認原資料は資格確認事業者が管理します。',

  'life_eb': '債権の 5 段階', 'life_h2': 'ストリーム登録から|償還・保証請求までの|5~段階。',
  'life_p': '必要な署名・上限条件・決済証跡が揃わない限り、次の段階へは進みません。',
  'stages': [
   ('01', 'ストリーム|登録', '証明者署名済みの発生額・支払済額を記録。', '台帳内の重複 ID を拒否。'),
   ('02', 'リスク|構造化', '与信判断・損失区分・保証枠を付与。', '期限切れ・失効鍵を拒否。'),
   ('03', '発行承認・|資金化', '資金見積を検証し、上限内の発行指図を生成。', '上限超過の発行を拒否。'),
   ('04', '譲渡・|入金照合', '市場への譲渡引き渡しと返済回ごとの照合を実行。', '譲渡制限の適合性を確認。'),
   ('05', '償還・|保証請求', '完済で消却申請、不履行時は全額保証遷移を検証。', '決済証跡のない請求を拒否。'),
  ],

  'rail_eb': '流通市場と決済インフラ', 'rail_h2': '取引市場や|決済レールから|独立した|ポート構造。',
  'rail_p': '債権の業務状態管理を、外部の取引市場や決済基盤から明確に切り離しています。',
  'rails': [
   ('zkFMI~ホスト・|市場連携', 'DeFMI · DeCCP · 市場引き渡し', 'DeFMI 専用ホストが債権発行と全額保証決済を検証。二次流通は相対・QOMM・OCLOB・外部市場へ引き渡します。', 'zkFMI の技術を見る', ZK + 'ja/technology.html', 'blue'),
   ('USDC・EURC~EVM~|アダプター', 'DeCCP 側の独立アダプター', 'DeCCP が EVM ステーブルコイン決済アダプターを提供。Aethel の資金供給・返済との接続にはアプリ連携が必要です。', 'zkfmi.com で EVM 連携を見る', ZK + 'ja/#netting', 'amber'),
   ('署名証跡レール|（銀行・ERP）', '運営者署名による証跡検証', '信頼する運営者が発行する予約・決済確認の署名を検証します。銀行・ERP 接続は導入先ごとに実装します。', 'GitHub で仕様を見る', REPO, 'teal'),
  ],
  'ports': [
   ('SettlementRail ポート', '保証枠の裏付けと、発行・解除・保証請求の決済証跡を検証します。'),
   ('QualificationPort ポート', '実名を Aethel に保存せず、DeKYX または発行者署名で役割ごとの適格性を確認します。'),
  ],

  'pilot_eb': 'パイロット導入', 'pilot_h2': '管理された|検証環境で、|構造化と|ポート連携を試す。',
  'pilot_p': '合成データを用いて、権限分離・損失区分・上限管理・レール連携を検証できます。',
  'steps': [
   ('01~·~ストリームを|構造化', 'テスト用ストリームに小口単位・損失区分・保証枠を設定します。'),
   ('02~·~検証ルールを|確認', '発行承認・入金照合・譲渡引き渡しと、不正遷移の拒否を確認します。'),
   ('03~·~テストレールへ|接続', 'DeFMI 専用ホスト、署名証跡テストレール、独自アダプターで検証します。'),
  ],
  'pilot_a': 'zkFMI パイロット案内', 'pilot_b': 'パイロット手順書（GitHub）', 'pilot_c': 'GitHub リポジトリ',
  'gate_h3': '研究段階・|監査方針',
  'gate_p': '検証環境向けの研究段階のソフトウェアです。実資産を投入しないでください。本番利用に向けた独立セキュリティ監査は未完了であり、導入には法域ごとの法的・運用評価が必要です。',

  'f_tag': '継続支払ストリーム債権とリスク構造化基盤。',
  'f_note': 'Aethel 開発元:',
  'skip': '本文へ移動', 'lang': 'EN', 'lang_href': '../', 'lang_code': 'en', 'navlabel': 'メイン',
 },
}


def diagram(d):
    g = d['dg']
    W, H = 1160, 392
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{escape(g["cap"])}">']
    # Panel 1: Real-Time Continuous Payment Stream
    o.append('<rect class="panel" x="0" y="0" width="336" height="324" rx="14"/>')
    o.append(f'<text class="t-lbl" x="24" y="34">{escape(g["s1_lbl"])}</text>')
    o.append(f'<text class="t-id" x="24" y="58">{escape(g["s1_sub"])}</text>')
    # Payer -> Continuous Stream Wave -> Payee
    o.append('<rect class="card" x="24" y="84" width="76" height="34" rx="7"/>')
    o.append(f'<text class="t-ttl" x="62" y="106" text-anchor="middle" style="font-size:12.5px">{escape(g["s1_from"])}</text>')
    o.append('<rect class="card" x="236" y="84" width="76" height="34" rx="7"/>')
    o.append(f'<text class="t-ttl" x="274" y="106" text-anchor="middle" style="font-size:12.5px">{escape(g["s1_to"])}</text>')
    o.append('<path class="arrow-teal" d="M106 101 H228 m-7 -5 l7 5 l-7 5"/>')
    # Live continuous waveform + shaded stream flow
    o.append('<path d="M24 202 L24 174 C56 154, 88 184, 120 162 C152 140, 184 176, 216 152 C248 134, 280 158, 312 142 L312 202 Z" fill="var(--blue-soft)"/>')
    o.append('<path d="M24 174 C56 154, 88 184, 120 162 C152 140, 184 176, 216 152 C248 134, 280 158, 312 142" fill="none" stroke="var(--blue)" stroke-width="2.2"/>')
    for cx, cy in [(68, 167), (120, 162), (172, 161), (224, 148), (276, 149)]:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="var(--blue)"/>')
    o.append('<path class="axis" d="M24 202 H312"/>')
    o.append(f'<text class="tick" x="168" y="220" text-anchor="middle">{escape(g["s1_wave"])}</text>')
    o.append('<rect class="tag" x="24" y="242" width="288" height="26" rx="6"/>')
    o.append(f'<text class="tag-t" x="36" y="259">{escape(g["s1_tag"])}</text>')
    o.append(f'<text class="t-mute" x="24" y="298">{escape(g["s1_note"])}</text>')

    # Arrow 1 -> Fan into 3 Derivative / Tranche Layers
    o.append('<path class="arrow" d="M344 162 H390 m-8 -6 l8 6 l-8 6"/>')

    # Panel 2: Derivative & Tranche Structuring
    o.append('<rect class="panel" x="402" y="0" width="380" height="324" rx="14"/>')
    o.append(f'<text class="t-lbl" x="426" y="34">{escape(g["s2_lbl"])}</text>')
    o.append(f'<text class="t-id" x="426" y="58">{escape(g["s2_sub"])}</text>')
    for i, (name, sub, who, cls) in enumerate(g['s2_items']):
        y = 80 + i * 68
        stroke = 'var(--blue)' if i == 0 else 'var(--line-2)'
        o.append(f'<rect x="426" y="{y}" width="332" height="56" rx="9" fill="#fff" stroke="{stroke}" stroke-width="1.2"/>')
        bar_fill = 'var(--blue)' if i == 0 else ('var(--ink-2)' if i == 1 else 'var(--line-2)')
        o.append(f'<rect x="426" y="{y}" width="6" height="56" rx="3" fill="{bar_fill}"/>')
        o.append(f'<text class="t-ttl" x="446" y="{y + 23}" style="font-size:13.5px">{escape(name)}</text>')
        o.append(f'<text class="t-sm" x="446" y="{y + 42}">{escape(sub)}</text>')
        o.append(f'<text class="sig" x="744" y="{y + 23}" text-anchor="end">{escape(who)}</text>')
    o.append(f'<text class="t-mute" x="426" y="302">{escape(g["s2_note"])}</text>')

    # Arrow 2
    o.append('<path class="arrow" d="M790 162 H836 m-8 -6 l8 6 l-8 6"/>')

    # Panel 3: Secondary Circulation & Live Waterfall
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
    roles = ''.join(f'<article class="cardx {cls}"><span class="num">{n}</span><h3>{phr(t)}</h3><p>{escape(b)}</p></article>' for n, t, b, cls in d['roles'])
    stages = ''.join(
        f'<li><span class="num">{escape(n)}</span><h3>{phr(t)}</h3><p>{escape(b)}</p>'
        f'<div class="ref">{escape(ref)}</div></li>'
        for n, t, b, ref in d['stages'])
    rails = ''.join(
        f'<article class="cardx {cls}"><span class="kicker">{escape(sub)}</span><h3>{phr(t)}</h3><p>{escape(b)}</p>'
        f'<a class="more" href="{href}">{escape(link)} <span class="arr">↗</span></a></article>'
        for t, sub, b, link, href, cls in d['rails'])
    ports = ''.join(f'<div class="port"><b>{escape(n)}</b><p>{escape(q)}</p></div>' for n, q in d['ports'])
    steps = ''.join(f'<article class="cardx"><h3>{phr(t)}</h3><p>{escape(b)}</p></article>' for t, b in d['steps'])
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
<h1>{phr(d['h1'])}</h1>
<p class="lede">{phr(d['lede'])}</p>
<div class="actions"><a class="btn primary" href="#rails">{escape(d['cta'])} <span class="arr">↓</span></a><a class="btn" href="#pilot">{escape(d['cta2'])} <span class="arr">↓</span></a></div>
</div>
<div class="hero-side"><b>{phr(d['side_b'])}</b>{escape(d['side'])}</div>
</div>
<div class="diagram">{diagram(d)}</div>
<ol class="diagram-list">{dg_list}</ol>
<p class="hero-note">{hero_note}</p>
</div></section>

<section class="section" id="roles"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['roles_eb'])}</p><div><h2>{phr(d['roles_h2'])}</h2><p>{escape(d['roles_p'])}</p></div></div>
<div class="roles-grid">{roles}</div>
<div class="sor-strip"><b>{escape(d['sor_title'])}</b><p>{escape(d['sor_body'])}</p></div>
</div></section>

<section class="section night" id="lifecycle"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['life_eb'])}</p><div><h2>{phr(d['life_h2'])}</h2><p>{escape(d['life_p'])}</p></div></div>
<ol class="stages">{stages}</ol>
</div></section>

<section class="section" id="rails"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['rail_eb'])}</p><div><h2>{phr(d['rail_h2'])}</h2><p>{escape(d['rail_p'])}</p></div></div>
<div class="rails">{rails}</div>
<div class="ports">{ports}</div>
</div></section>

<section class="section bg-2" id="pilot"><div class="wrap">
<div class="head"><p class="eyebrow">{escape(d['pilot_eb'])}</p><div><h2>{phr(d['pilot_h2'])}</h2><p>{escape(d['pilot_p'])}</p></div></div>
<div class="cards">{steps}</div>
<div class="actions pilot-actions"><a class="btn primary" href="{zk}#pilot">{escape(d['pilot_a'])} <span class="arr">↗</span></a><a class="btn" href="{POC}">{escape(d['pilot_b'])} <span class="arr">↗</span></a><a class="btn" href="{REPO}">{escape(d['pilot_c'])} <span class="arr">↗</span></a></div>
<div class="gate"><h3>{phr(d['gate_h3'])}</h3><p>{escape(d['gate_p'])}</p></div>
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
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1e3a8a"/>'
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

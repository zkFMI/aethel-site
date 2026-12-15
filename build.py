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
  'title': 'Aethel · Turn Recurring Payment Contracts into Financeable Assets',
  'description': 'Aethel lets independent credit assessors, guarantors, funders, and servicers collaborate to finance recurring payment contracts across B2B, payroll, and B2C while cash moves directly through your bank or stablecoin vaults.',
  'nav': [('roles', 'Five Roles'), ('lifecycle', 'How It Moves'), ('rails', 'Settlement Options'), ('pilot', 'Run a Pilot')],
  'eyebrow': 'Aethel · Recurring Receivables Infrastructure', 'by': 'by æmeth',
  'h1': 'Turn recurring payment contracts into financeable assets.',
  'lede': 'Independent credit assessors, guarantors, funders, and servicers collaborate on any recurring payment contract while Aethel never touches cash.',
  'cta': 'See Settlement Options', 'cta2': 'Run a Pilot',
  'side_b': 'B2B contracts, payroll streams, and B2C recurring payments.',
  'side': 'Supplier schedules, monthly payroll, or B2C rent and subscriptions. Specialists split credit, guarantees, and funding while cash moves direct.',
  'hero_note': ['Never Holds Cash', 'Five Independent Roles', 'Works With Banks or USDC', 'Post-Quantum Ready'],
  'dg': {
   's1_lbl': '01 · RECURRING PAYMENT CONTRACT', 's1_sub': 'Payer + Payee · 6-Month Schedule',
   'ticks': ['M+1', 'M+2', 'M+3', 'M+4', 'M+5', 'M+6'],
   's1_tag': 'Both parties sign · Blocks duplicates', 's1_note': 'Agreed schedule with tamper-proof history',
   's2_lbl': '02 · INDEPENDENT APPROVALS', 's2_sub': 'Separate specialists · Scoped keys',
   's2_items': [
    ('Credit Check', 'Time-limited credit approval', 'Assessor', 'blue'),
    ('Guarantee', 'Loss cover · Amount stays private', 'Guarantor', 'amber'),
    ('Funding', 'Advances cash within contract cap', 'Funder', 'teal'),
   ],
   's3_lbl': '03 · DIRECT SETTLEMENT',
   's3_top': 'Your Payment Rail', 's3_top_sub': 'USDC & EURC · zkFMI · Banks',
   's3_mid': 'Payment Confirmed', 's3_mid_sub': 'Updates after funds clear',
   's3_ok': 'Paid in full → Closed', 's3_def': 'Unpaid → Guarantee claim',
   'cap': 'Aethel tracks contract approvals and payment status. All cash, guarantees, and KYC/KYB records stay with your banks and providers.',
  },
  'dg_list': [
   ('Recurring Payment Contract', 'Payer and payee sign an agreed payment schedule (B2B, payroll, or B2C), preventing outdated versions or double-financing of the same contract.'),
   ('Independent Approvals', 'Separate specialists approve credit, commit loss guarantees, and offer funding strictly for that specific contract.'),
   ('Direct Settlement', 'Advances, collections, and guarantee claims update only after verified settlement on USDC & EURC vaults, zkFMI, or bank rails.'),
  ],

  'roles_eb': 'Five Independent Roles', 'roles_h2': 'Every specialist holds only the authority their job requires.',
  'roles_p': 'Role-scoped keys separate underwriting, guarantees, funding, and servicing. One institution can still hold multiple roles with separate keys.',
  'roles': [
   ('01', 'Contract Verification', 'Verifies both signatures on the latest schedule and blocks duplicate registration.', 'blue'),
   ('02', 'Credit Assessment', 'Issues time-limited credit approval tied to one contract version.', 'blue'),
   ('03', 'Confidential Guarantee', 'Commits reserve-backed loss cover, with optional privacy on guarantee size.', 'amber'),
   ('04', 'Funding', 'Submits executable financing offers capped at remaining principal.', 'teal'),
   ('05', 'Collection & Servicing', 'Logs payments, arrears, and defaults safely without double-counting.', 'teal'),
  ],
  'sor_title': 'Where Your Data Stays',
  'sor_body': 'KYC/KYB records stay with your compliance provider; cash and reserves stay in your bank or vault. Aethel stores only approvals and hashes.',

  'life_eb': 'How a Receivable Moves', 'life_h2': 'Five clear stages from signed contract to final payout.',
  'life_p': 'Each stage advances only on verified signatures and settlement confirmations.',
  'stages': [
   ('01', 'Register Contract', 'Verify payer and payee signatures and enroll the schedule.', 'Blocks outdated versions & duplicates.'),
   ('02', 'Approve & Insure', 'Attach valid credit approval and optional loss guarantee.', 'Blocks expired approvals & revoked keys.'),
   ('03', 'Fund & Issue', 'Match offers within principal and activate once cash clears.', 'Blocks over-borrowing & unfunded issues.'),
   ('04', 'Collect', 'Record scheduled payments, arrears, or cures over the term.', 'Blocks duplicate payouts & stray updates.'),
   ('05', 'Close or Claim', 'Close on full repayment, or trigger guarantee claim on default.', 'Blocks unverified claims & early release.'),
  ],

  'rail_eb': 'Three Settlement Options', 'rail_h2': 'Use the payment rail your treasury already runs on.',
  'rail_p': 'Contract rules stay decoupled from money movement across vaults, zkFMI, or banks.',
  'rails': [
   ('USDC & EURC Vault Settlement', 'Ethereum, Avalanche & Base', 'Settles advances and collections directly between custody vaults via zkFMI’s zero-balance router.', 'Stablecoin rail on zkfmi.com', ZK + '#netting', 'amber'),
   ('zkFMI Confidential Settlement', 'Private & Post-Quantum', 'Settles payments and guarantee reserves on zkFMI with full counterparty and pricing privacy.', 'zkFMI Technology', ZK + 'technology.html', 'blue'),
   ('Existing Bank & ERP Rails', 'Zero Blockchain Required', 'Connects to core banking or ERP via digitally signed settlement and reserve confirmations.', 'Integration Spec (GitHub)', REPO, 'teal'),
  ],
  'ports': [
   ('Settlement Confirmation', 'Verifies active guarantee reserves and confirmed cash movement on your chosen rail.'),
   ('Eligibility Check', 'Verifies role compliance without storing raw KYC/KYB documents in Aethel.'),
  ],

  'pilot_eb': 'Run a Pilot', 'pilot_h2': 'Test every role and payment flow in a safe sandbox.',
  'pilot_p': 'Verify role separation, guardrails, and rail adapters before production.',
  'steps': [
   ('01 · Assign Role Keys', 'Issue separate signing keys for credit, guarantee, funding, and servicing.'),
   ('02 · Verify Flows & Guardrails', 'Run end-to-end payouts and confirm expired or duplicate actions are blocked.'),
   ('03 · Connect Sandbox Rail', 'Test with USDC/EURC testnets, local zkFMI, or a bank sandbox adapter.'),
  ],
  'pilot_a': 'Explore zkFMI Pilots', 'pilot_b': 'Pilot Guide (GitHub)', 'pilot_c': 'View Source on GitHub',
  'gate_h3': 'Open Source & Pre-Audit Transparency',
  'gate_p': 'Open-source Rust with no token and zero custody. Pilots use sample data and sandboxes; third-party security audits precede live funds.',

  'f_tag': 'Turn recurring payment contracts into financeable assets.',
  'f_note': 'Aethel is built by',
  'skip': 'Skip to content', 'lang': '日本語', 'lang_href': 'ja/', 'lang_code': 'ja', 'navlabel': 'Main',
 },
 'ja': {
  'title': 'Aethel · 継続的な支払契約を、資金調達できる債権へ',
  'description': 'Aethel（エーテル）は、B2B 取引、給与支払い、B2C 定期支払などあらゆる継続的な支払契約を資金調達可能な債権に変えるソフトウェアです。与信審査・信用保証・資金供給・回収を別々の専門機関が安全に分担でき、資金は既存の口座間で直接決済されます。',
  'nav': [('roles', '5つの役割'), ('lifecycle', '取引の流れ'), ('rails', '3つの決済手段'), ('pilot', 'パイロット導入')],
  'eyebrow': 'Aethel · 継続支払・債権ファイナンス基盤', 'by': 'æmeth 開発',
  'h1': '継続的な支払契約から、資金調達できる債権へ。',
  'lede': '与信審査・信用保証・資金供給・回収を独立した専門機関で分担し、資金を一切預からず継続的な支払契約を債権化します。',
  'cta': '3つの決済手段を見る', 'cta2': 'パイロット導入',
  'side_b': 'B2B 売掛債権、給与支払い・前払い、B2C 定期支払に対応。',
  'side': '取引先契約、月次給与、家賃・学費・サブスクまで対象。専門機関が役割を分担し、資金は受取人の口座へ直接届きます。',
  'hero_note': ['顧客資金の不保持', '5つの役割を独立分担', '銀行口座・USDC/EURC対応', '耐量子セキュリティ'],
  'dg': {
   's1_lbl': '01 · 当事者間の継続支払契約', 's1_sub': '支払側＋受取側 · 6ヶ月間の支払予定',
   'ticks': ['M+1', 'M+2', 'M+3', 'M+4', 'M+5', 'M+6'],
   's1_tag': '双方の電子署名 · 二重譲渡を自動防止', 's1_note': '合意した支払予定と改ざん不能な更新履歴',
   's2_lbl': '02 · 専門機関ごとの独立承認', 's2_sub': '役割ごとに独立した署名鍵で承認',
   's2_items': [
    ('与信審査', '有効期限つきの与信承認', '審査機関', 'blue'),
    ('信用保証', '保証枠を確保 · 金額の非公開に対応', '保証機関', 'amber'),
    ('資金供給', '契約元本の範囲内で資金を供給', '資金提供者', 'teal'),
   ],
   's3_lbl': '03 · 口座間で直接決済',
   's3_top': '選べる決済ルート', 's3_top_sub': 'USDC/EURC · zkFMI · 銀行',
   's3_mid': '着金・決済を確認', 's3_mid_sub': '決済完了後にのみ記録を更新',
   's3_ok': '完済 → 契約を正常終了', 's3_def': '未払い → 保証機関へ請求',
   'cap': 'Aethel が記録するのは契約の承認状況と決済ステータスのみです。資金・保証枠・本人確認（KYC/KYB）情報は各金融機関・専門事業者の手元にとどまります。',
  },
  'dg_list': [
   ('当事者間の継続支払契約', '支払側と受取側が合意した支払スケジュール（B2B・給与・B2C）に署名し、古い契約書の流用や二重の資金調達を防ぎます。'),
   ('専門機関ごとの独立承認', '与信審査・信用保証・資金供給の各機関が、それぞれの担当範囲に限定した署名鍵で同じ契約を承認します。'),
   ('口座間で直接決済', '資金の実行・回収・保証請求は、USDC/EURC・zkFMI・銀行口座での着金確認後にのみステータスが更新されます。'),
  ],

  'roles_eb': '5つの独立した役割', 'roles_h2': '専門機関ごとに権限を分け、利益相反をなくす。',
  'roles_p': '役割ごとに別の署名鍵を割り当て、審査・保証・資金供給・回収を厳密に分離します。1社で複数役割を兼務することも可能です。',
  'roles': [
   ('01', '契約内容の確認', '支払側・受取側双方の署名を確認し、二重登録を防ぎます。', 'blue'),
   ('02', '与信審査', '特定の契約版に対して有効期限つきの与信承認を発行します。', 'blue'),
   ('03', '信用保証', '保証枠の裏付け付きで損失補償を確約（金額の非公開にも対応）。', 'amber'),
   ('04', '資金供給', '残元本を上限に融資・買取条件を提示し、過剰調達を防ぎます。', 'teal'),
   ('05', '回収・サービシング', '入金・延滞・デフォルトを二重計上なく記録します。', 'teal'),
  ],
  'sor_title': 'データと資金の保管場所',
  'sor_body': 'KYC/KYB はコンプライアンス事業者、資金と保証枠は銀行・カストディ口座にとどまります。Aethel は承認履歴とハッシュのみを保持します。',

  'life_eb': '債権が動く5つのステップ', 'life_h2': '契約登録から完済・保証履行まで、5段階の明確なルール。',
  'life_p': '必要な署名と着金確認が揃わない限り、次の段階へは進みません。',
  'stages': [
   ('01', '契約の登録', '双方の署名を確認し、引受条件に沿って契約を登録。', '旧版流用・二重登録をブロック。'),
   ('02', '与信承認と保証', '期限内の与信承認と、必要に応じた保証枠を付与。', '期限切れ・無権限承認をブロック。'),
   ('03', '資金供給と発行', '元本内で条件確定し、着金確認後に債権を有効化。', '過剰調達・着金前発行をブロック。'),
   ('04', '回収管理', '定期入金・延滞・遅延解消を順次記録。', '二重計上・権限外更新をブロック。'),
   ('05', '完済・保証請求', '全額入金でクローズ、不払い確定で保証請求へ。', '未確認請求・早期解除をブロック。'),
  ],

  'rail_eb': '3つの決済手段', 'rail_h2': 'いまお使いの銀行口座にも、ステーブルコインにも対応。',
  'rail_p': '契約の承認管理と送金ルートを分離し、業務に合う決済手段を選べます。',
  'rails': [
   ('USDC・EURC カストディ口座決済', 'Ethereum / Avalanche / Base', '残高ゼロの決済コントラクト経由で、カストディ口座間を直接決済します。', 'zkfmi.com で口座決済を見る', ZK + 'ja/#netting', 'amber'),
   ('zkFMI 機密決済ネットワーク', '取引非公開 · 耐量子暗号', '金額・料率・保証額を伏せたまま、zkFMI 上で決済と保証枠確保を完結します。', 'zkFMI の技術を見る', ZK + 'ja/technology.html', 'blue'),
   ('既存の銀行口座・ERP 連携', 'ブロックチェーン不要', '銀行・カストディアン署名済みの着金・保証確認データで決済を確定します。', 'GitHub で仕様を見る', REPO, 'teal'),
  ],
  'ports': [
   ('決済完了の確認（Settlement）', '選択した決済ルート上の保証枠有効性と実際の着金を確認します。'),
   ('参加資格の確認（Eligibility）', 'KYC/KYB 生データを保存せず、役割ごとの適格性のみを確認します。'),
  ],

  'pilot_eb': 'パイロット導入', 'pilot_h2': 'テスト環境で、役割分担と決済連携を一通り試す。',
  'pilot_p': '本番接続前に、権限分離・エラー防止・決済連携を安全に検証できます。',
  'steps': [
   ('01 · 役割ごとに鍵を分ける', '審査・保証・資金供給・回収に独立した署名鍵を発行します。'),
   ('02 · 通常・異常系を検証', '登録から完済までと、期限切れ・重複のブロック動作を確認します。'),
   ('03 · テスト決済ルート接続', 'USDC/EURC テストネット、zkFMI、または銀行サンドボックスで試します。'),
  ],
  'pilot_a': 'zkFMI パイロット案内', 'pilot_b': 'パイロット手順書（GitHub）', 'pilot_c': 'GitHub リポジトリ',
  'gate_h3': 'オープンソース公開と第三者監査',
  'gate_p': '独自トークンなし・資金不保持のオープンソース（Rust）。検証は匿名データとテスト環境限定で、本番前に第三者監査を実施します。',

  'f_tag': '継続的な支払契約を、資金調達できる債権へ。',
  'f_note': 'Aethel 開発元:',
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
<div class="actions pilot-actions"><a class="btn primary" href="{zk}#pilot">{escape(d['pilot_a'])} <span class="arr">↗</span></a><a class="btn" href="{POC}">{escape(d['pilot_b'])} <span class="arr">↗</span></a><a class="btn" href="{REPO}">{escape(d['pilot_c'])} <span class="arr">↗</span></a></div>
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

# -*- coding: utf-8 -*-
"""Static site generator for adamsonbrothers.com (Render build).

Content carried over from the WordPress theme (inc/page-content.php,
inc/faq.php, inc/seo.php) with image paths rewritten to /img/ and two
wording adjustments per the 2026-12-27 instruction: any fundraising is
issuer-driven and self-administered; Adamson Brothers acts as advisor.

Run:  python build.py   (writes into ../site/)
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", "site"))
BASE = "https://adamsonbrothers.com"
SITE_NAME = "Adamson Brothers Corp. — Exchange Listing Advisory"
EMAIL = "info@directlylisted.com"
WA = "https://wa.me/19495292500?text=Hello%20%E2%80%94%20I%20would%20like%20to%20discuss%20an%20exchange%20listing."

# ---------------------------------------------------------------------------
# Keywords (verbatim from inc/seo-keywords.php)
# ---------------------------------------------------------------------------
KEYWORDS = [
    'Adamson Brothers', 'Adamson Brothers Corp', 'Adamson Brothers Corp.', 'adamsonbrothers.com',
    'Adamson Brothers Wyoming corporation', 'Adamson Brothers broker dealer', 'Adamson Brothers CRD 46684',
    'Adamson Brothers FINRA', 'Adamson Brothers BrokerCheck', 'exchange listing advisory',
    'exchange listing advisor', 'exchange listing advisory firm', 'NYSE listing advisor',
    'NASDAQ listing advisor', 'listing advisory firm', 'stock exchange listing consultant',
    'listing readiness assessment', 'exchange qualification strategy', 'uplisting advisor',
    'OTC to NASDAQ uplisting', 'OTC to NYSE uplisting', 'going public advisor', 'Andy Altahawi gallery',
    'Andy Altahawi photos', 'University of Szeged PhD finance', 'cross-border law practice',
    'international cross-border law', 'cross-border legal counsel', 'cross border attorney',
    'international attorney', 'co-counsel with US attorneys', 'foreign issuer US listing',
    'foreign issuer NASDAQ listing', 'foreign issuer NYSE listing',
    'international company going public in the US', 'US listing for foreign companies',
    'cross-border M&A counsel', 'international commercial arbitration', 'cross-border corporate structuring',
    'US holding company for foreign issuer', 'Prudential Securities', 'Wick Simmons NASDAQ',
    'Andy Altahawi Adamson Brothers', 'Andy Altahawi profile', 'Andy Altahawi listing advisor',
    'Andy Altahawi', 'Altahawi', 'Andy', '#andy Altahawi', '@andy Altahawi', 'NYSE direct listing',
    'NYSE', 'IPO', 'alternative NYSE listing', 'NYSE direct listing requirements',
    'Advantages of listing on NYSE Companies', 'direct NYSE listing', 'NASDAQ direct listing', 'NASDAQ',
    'alternative', 'listing process', 'NASDAQ direct listing requirements',
    'Advantages of listing on NASDAQ Companies', 'with direct NASDAQ listing', 'Direct listing',
    'Going public without an IPO', 'Stock exchange direct listing', 'Non-IPO listing',
    'Benefits of direct listing', 'Direct listing companies', 'Direct listing requirements',
    'Wall Street Journal', 'the WSJ', 'finance', 'fintech', 'Kiplinger Magazine-USA', 'MarketWatch',
    'Financial Times', 'investing', 'Bloomberg', 'Markets', 'CNN', 'Business Money', 'CNBC', 'financial',
    "Barron's Magazine", "Barron's", 'Forbes', 'Killer Startups', 'entrepreneurs', 'business endeavors',
    'Economist', 'Fortune', 'Investopedia', 'investment', 'market', 'deal maker',
    'newcomers directly Listed', 'Directly listed', 'Entrepreneur', 'Direct Exchange Listing',
    'Fast Company', 'Motley Fool', 'Inc', 'Money', 'Wefunder', 'Republic', 'SeedInvest', 'StartEngine',
    'GoFundMe', 'Fundly', 'DonorsChoose', 'Classy', 'Financial Advisors', 'NASDAQ LISTING ADVISOR',
    'listing consultant', 'International Finance Magazine', 'Financial Planning Magazine',
    'Global Banking And Finance', '1934 Act', '1933 Act', '506b', '506c', 'Reg A+', 'Reg D', 'Reg S',
    'pipe', 'Smart Investor', 'New York Stock Exchange Direct Listing', 'DPO', 'SEC', 'Money magazine',
    'Kiplinger', 'The Economist', 'securities and exchange commission', 'amro Altahawi',
    'DPO. Regulation A+ platform', 'Free regulation A listing', 'regulation A offerings', 'Reg A expert',
    'mini ipo', 'Reg A offering', 'Go public', 'IPO listing', 'IPO issue', 'buy stocks', 'Kickstarter',
    'IPO center', 'direct DPO', 'NASDAQ listing', 'NYSE listing', 'initial public offering',
    'an initial public offering', 'latest ipo', '506 offering', 'current ipo offerings',
    'business fundraising sites', 'Razoo', 'Indiegogo', 'best ipo', 'ipo offers', 'Crowdrise', 'reg yy',
    'start up', 'crowdfunding. crowdfunding portal', 'Crowdfunder', 'Reg A crowdfunding',
    'Regulation A+ crowdfunding', 'crowdfunding attorney', 'crowdfunding lawyer', 'title iii crowdfunding',
    'crowdfunding for individuals', 'start crowdfunding', 'crowdfunding organizations',
    'crowdfunding without fees', 'top crowdfunding platforms', 'raising money through crowdfunding',
    'crowdfunding campaign', 'campaign crowdfunding', 'top crowdfunding campaigns',
    'best crowdfunding campaigns', 'crowdfunding campaign help', 'best crowdfunding sites',
    'best crowdfunding sites for small business', 'top 10 crowdfunding sites', 'top 5 crowdfunding sites',
    'most popular crowdfunding sites 2017', 'most successful crowdfunding sites',
    'list of crowdfunding sites', '2026', '2027', '2028', '2029', '2030', '2031', '2032', '2033', '2034',
    '2035', '2015 ipo calendar', 'ipo 2015 calendar', 'stock ipo calendar', 'ipo calendar',
    'ipo calendar 2015', 'new ipo calendar', 'upcoming ipo calendar', 'best money raising sites',
    'money raising sites', 'site to raise money for projects', 'sites to help raise money',
    'raise money for project', 'raise funds for your project', 'crowd raising websites',
    'website to raise money', 'WallStreet journal', 'S1', 'S-1', 'Reg D 506B', 'Reg D506C',
    'Reg A offering platform', 'Reg A+ Platform', 'Reg A+ SEC', 'filing', 'Reg A+ attorney',
    'Reg A+ offering platform', 'Reg A+ portal', 'Reg A+ website', 'reg a', 'platform', 'Reg A Platform',
    'Reg A tier 2', 'Reg A+ tier 2', 'regulation a', 'regulation a offering', 'Regulation A+',
    'Regulation A attorney', 'Regulation A portal', 'Regulation A+ offering platform',
    'Regulation A+ Platform', 'Regulation A platform', 'SEC attorney', 'SEC lawyer',
    'website crowdfunding', 'crowdfunding websites for small business', 'popular crowdfunding websites',
    'international crowdfunding websites', 'crowdfunding websites', 'top crowdfunding websites', 'IPOFLOW',
    'Investment banking', 'Banking', 'Tycon partners', 'Going public', 'expert',
    'Manhattan Street capital', 'shell Raising Capital', 'SPAC', 'using a Regulation A+',
    'Mini-IPO SEC.gov', 'Wikipedia', 'A+ Offering', 'JOBS Act', 'WRH+Co', 'Regulation A+ Offering',
    'Hype or Reality? Crowdfund', 'Insider', 'MOFO', 'Jumpstarter', 'Summarize Title IV', 'New Reg A+',
    'Solution', 'What Is Reg A', 'What Startups', 'Reg A+ equity', 'How Regulation A+ Works',
    'Equity Crowdfunding', 'Fund Athena', 'Blank-check', 'Blank Check', 'Colonial Stock', 'Securities',
    'Regulation', 'We Found A Reg Infographic', 'Title IV Reg A+', 'Blog Regulation A+', 'Securex Filings',
    'LLC', 'coporation', 'corporations', 'crowdfund.co', 'www.directlylisted.com',
    'Fundraise Reg A Offering', 'The Securities and Exchange Commission', 'CrowdExpert',
    'Testing the Waters', 'Crowdfunding', 'Regulation A+ SEC EquityNet', 'reg a+ offerings regulation',
    'a+ Investopedia', 'reg a+ offerings', 'rules regulation', 'a+ crowdfunding',
    'offering requirements regulation a+', 'Investopedia reg a+', 'companies regulation a+',
    'summary regulation a+', 'real estate', 'My Mini-IPO', 'Company Goes Public', 'Via Reg A+',
    'on OTCQX FundersClub', 'enable Reg A+', 'raises on the platform', 'Securities Regulation s',
    'what is reg a+', 'crowdfunding platforms', 'ipo reg a+', 'offerings regulation a+',
    'rules regulation s', 'offering requirements', 'SlideShare', 'regulation a securities act of 1933',
    'jobs act 106', 'reg a tier 2 offering', 'text', 'offering regulation', 'a plus regulation',
    'SEC Approves', 'New "Reg A+"', 'Rules for Crowdfunding', 'vs regulation d',
    'difference between reg a and reg d', 'rule 506', 'of regulation d', '506 B', 'Regulation D',
    'Rule 506(b) vs Rule 506(c)', 'series 7', 'regulations', 'Funded Resources', 'on Regulation A+',
    'OTC Markets', 'Tripoint', 'FINRA Jumpstart', 'Our Business Startups Jobs act', 'Tycon', 'approval',
    'SEC qualification', 'Equity Investment', 'Equity Venture', 'Goldman Sachs', 'Merrill Lynch',
    'Reg "A"', 'security exchange commission', 'Bank', 'capital raise', 'raise capital',
    'raising capital', 'funding venture capital', 'crowdsourced private equity', 'convertible debt',
    'Circle Up', 'Angel List', 'Endurance Lending Network', 'Somnolent Rocket Hub Grow',
    'Venture Community Micro', 'Ventures Cash From the Crowd', 'entrepreneur entrepreneurship',
    'investors', 'money success', 'tech companies', 'energy companies', 'angel funding',
    'angel investors', 'biotech companies', 'early-stage', 'VC finra', 'tech capital raise',
    'energy capital', 'raise technology', 'crowdfunding tech', 'crowdfunding energy',
    'crowdfunding biotech', 'capital investors', 'debt crowdfunding', 'convertible notes', 'early stage',
    'finance early', 'stage investing companies', 'investment companies', 'invest in companies',
    'investing basics', 'how to invest raise investment', 'deals seed stage',
    'crowdfunding campaigns capital', 'raising campaigns', 'accredited investors',
    'unaccredited investors', 'offering investment', 'offering equity', 'offering startups',
    'startup equity', 'net fundable', 'title I', 'title ii', 'title iii', 'title iv', 'startup engine',
    'AngelList', 'crowdfund', 'Online Business', 'Funding GoFundMe', 'UBS Wealth', 'Management',
    'Online Business Funding', 'Micro ventures', 'Equity Net', 'cutting edge', 'capital circle up',
    'roof stock', 'funded', 'national exchange listed', 'stock market', 'NASADAQ direct listing',
    'NASDAQ conventional listing', 'NYSE exchange listing', 'crowd seed investment', 'seed investors',
    'seed company', 'venture', 'Corp .', 'Facebook', 'twitter', 'LinkedIn', 'synergy',
    'Initial public offerings', 'profiles',
]

# ---------------------------------------------------------------------------
# Meta descriptions (verbatim from inc/seo.php)
# ---------------------------------------------------------------------------
DESCRIPTIONS = {
    '': 'Adamson Brothers Corp. — exchange listing advisory since 1998. NYSE and NASDAQ direct and conventional listings, issuer-driven Regulation A+ mini-offerings, and OTC uplistings, plus an international cross-border law practice. Founded in the New York metropolitan area as a FINRA broker-dealer (CRD #46684); a Wyoming corporation since 2024.',
    'our-story': 'The story of Adamson Brothers Corp.: founded in the New York metropolitan area in 1998 as an SEC- and FINRA-registered broker-dealer (CRD #46684) by former Prudential Securities SVP Andy Altahawi, grown into a multi-office trading and corporate finance firm, organized as a Wyoming corporation in 2024, and reborn as the exchange listing advisory house it is today.',
    'andy-altahawi': 'The full professional profile of Andy Altahawi: international attorney in practice since 1988, Senior Vice President of Investment Banking at Prudential Securities (1994), founder and CEO of Adamson Brothers (CRD #46684), and exchange listing advisor for NYSE and NASDAQ issuers worldwide.',
    'exchange-listing-advisory': 'Exchange listing advisory from Adamson Brothers: NYSE and NASDAQ listing readiness, qualification strategy, S-1/F-1 and Regulation A+ documentation coordination, exchange applications, and advisory through the first day of trading — for U.S. and international issuers.',
    'direct-listings': 'Direct listings on NYSE and NASDAQ: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, timelines, and how Adamson Brothers takes companies from readiness to the opening trade.',
    'regulation-a-going-public': 'Issuer-driven Regulation A+ Tier 2 offerings up to $75 million — the JOBS Act mini-offering. Testing the waters, Form 1-A, SEC qualification, and pairing a public raise with a NASDAQ or NYSE listing. Plus S-1, Reg D 506(b)/506(c), and Reg S tracks, advised by Adamson Brothers.',
    'uplistings': 'Uplisting advisory from Adamson Brothers: moving companies from OTCQX, OTCQB, and Pink onto NASDAQ or NYSE through gap analysis against exchange standards and a managed qualification campaign — price, float, shareholders, financial tests, and governance.',
    'sec-comments': "Andy Altahawi's public SEC comment letters on regulations in the public discourse — Regulation NMS trade-through rule (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery (S7-2026-25), and Regulation Crypto Assets (S7-2026-27) — each linked as a full PDF on sec.gov.",
    'gallery': "Photo gallery of Andy Altahawi — founder of Adamson Brothers Corp. — at the NYSE opening bell, the NASDAQ MarketSite, Wall Street, and the Dubai cross-border desk, together with the firm's brand marks.",
    'sitemap': 'Sitemap of adamsonbrothers.com — every page of the Adamson Brothers exchange listing advisory site: the firm, listing advisory, cross-border law, regulatory record, FAQ, gallery, and contact.',
    'cross-border-law': 'The cross-border law practice of Adamson Brothers — international counsel since 1988: cross-border M&A, joint ventures, international commercial arbitration, governance counsel, and structuring foreign issuers for U.S. capital markets, in co-counsel with U.S.-admitted attorneys.',
    'record': 'Record and Regulatory History of Andy Altahawi — the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.',
    'longfin-statement': "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
    'faq': "Frequently asked questions about Adamson Brothers, NYSE and NASDAQ direct and conventional listings, issuer-driven Regulation A+ mini-offerings, OTC uplistings, cross-border listings for international companies, fees, timelines, and the firm's regulatory record.",
    'contact': 'Contact Adamson Brothers Corp. for confidential consultations on NYSE and NASDAQ listings, direct listings, issuer-driven Regulation A+ offerings, uplistings, and cross-border legal matters. Email info@directlylisted.com or WhatsApp +1 949-529-2500.',
}

# ---------------------------------------------------------------------------
# FAQ (verbatim from inc/faq.php)
# ---------------------------------------------------------------------------
FAQ = [
    ("The firm & how an engagement works", [
        ("What is Adamson Brothers?",
         "Adamson Brothers Corp. is an exchange listing advisory firm that guides companies onto NYSE and NASDAQ through direct listings, conventional listings, issuer-driven Regulation A+ offerings, and uplistings from the OTC markets. The firm was organized in December 1998, operated in the New York metropolitan area as an SEC- and FINRA-registered broker-dealer from 1999 to 2007, and was organized as a Wyoming corporation in 2024; after its broker-dealer registration ended, it became the specialized advisory house it is today. A second segment — the international cross-border law practice of founder Andy Altahawi — handles the corporate structuring, contracts, and arbitration behind transactions that cross borders."),
        ("Is Adamson Brothers a broker-dealer, investment adviser, or funding portal?",
         "No. Adamson Brothers Corp. is an advisory and consulting firm — it is not currently a registered broker-dealer, investment adviser, underwriter, or funding portal, and it does not offer, sell, or recommend securities. The firm operated in the New York metropolitan area as a FINRA-registered broker-dealer from 1999 to 2007; that full registered history is public at FINRA BrokerCheck under CRD #46684. Today the firm provides listing readiness, exchange qualification strategy, and transaction coordination, with U.S. legal work performed by U.S.-admitted securities attorneys in co-counsel."),
        ("How does an engagement work, step by step?",
         "An engagement runs in four phases. First, a confidential readiness assessment measures the company against the target exchange's current quantitative and governance standards. Second, preparation: corporate housekeeping, audited financials, governance build-out, and the disclosure document — an S-1, F-1, or Regulation A+ Form 1-A — coordinated with U.S.-admitted securities counsel and auditors. Third, qualification: the SEC review process run in parallel with the exchange application and dialogue with NASDAQ or NYSE listing qualifications staff. Fourth, listing: approval, the opening trade, and the transition into life as a reporting public company."),
        ("What does Adamson Brothers handle, and what does the company handle?",
         "Adamson Brothers coordinates the listing workstream end to end — readiness assessment, exchange strategy, preparation of SEC-style documentation with U.S.-admitted counsel, exchange applications, transfer agent and DTC coordination, and the run-up to the first day of trading. The company provides accurate information about its business, audited or auditable financials, cooperation with counsel and auditors, and the final decisions that belong to management: valuation, raise size, governance composition, and timing. Any fundraising is issuer-driven and self-administered — the company conducts its own offering, and Adamson Brothers acts as advisor."),
        ("How do fees work?",
         "Fees are scoped to the engagement and agreed in writing before any work begins — there is no standard menu, because a Regulation A+ mini-offering, a conventional listing, and an OTC uplisting are different projects. Every engagement begins with a confidential conversation and a candid assessment, including, where it is the honest answer, that a listing path does not fit. Contact the firm at info@directlylisted.com or WhatsApp +1 949-529-2500 to scope a mandate."),
        ("Is the first conversation confidential?",
         "Yes. Consultations are confidential and without obligation, and a mutual NDA can be signed before any substantive information changes hands. Law firms approaching the practice for cross-border co-counsel receive a conflicts check before any substance is discussed."),
    ]),
    ("Direct listings & the exchanges", [
        ("What is a direct listing?",
         "A direct listing (also called a direct exchange listing or non-IPO listing) takes a company onto NYSE or NASDAQ by registering its existing shares for public trading rather than selling new shares through an underwriting syndicate — the market, not an underwriter, discovers the opening price. Existing shareholders gain liquidity from the first day of trading, with no lock-up period, no underwriting discount, and substantially lower transaction costs than a traditional IPO. Disclosure obligations are the same as for any public company: an SEC-reviewed registration statement or offering circular, audited financials, and ongoing reporting."),
        ("How is a direct listing different from an IPO?",
         "The difference is the mechanism of arrival: an IPO sells new shares through underwriters who fix the price the night before trading, while a direct listing registers existing shares and lets the market set the opening price. A direct listing avoids the underwriting discount (traditionally around 7%), imposes no lock-up on existing holders, and requires no dilution — a company that does not need new capital does not have to issue new shares to go public. A company that does need capital can pair the listing with an issuer-driven Regulation A+ or registered offering, conducted and administered by the issuer itself."),
        ("What are the NASDAQ direct listing requirements?",
         "NASDAQ listing standards vary by tier — Capital Market, Global Market, and Global Select — and cover round-lot shareholder minimums (roughly 300–450 holders depending on tier), minimum unrestricted public float and float market value, a minimum bid price (typically $4.00), and financial tests based on equity, market value, or earnings, plus corporate governance rules including an independent board majority and audit committee. Requirements change; every Adamson Brothers engagement begins with a requirements analysis against the current NASDAQ rulebook."),
        ("What are the NYSE direct listing requirements?",
         "For a NYSE direct listing the benchmark distribution standards are 400 round-lot shareholders, 1.1 million publicly held shares, a $4.00 minimum share price, and — for a primary direct floor listing — an aggregate market value of publicly held shares around the $100 million benchmark, together with the governance standards of the NYSE Listed Company Manual. As with NASDAQ, the standards are detailed and periodically amended, so the engagement starts with a current-rules gap analysis."),
        ("How long does it take to list on NYSE or NASDAQ?",
         "A well-prepared company typically completes the process in roughly six to twelve months, though the honest answer depends on the state of its financial audits, governance, and corporate records. The long poles are almost always the audit and the SEC review cycle; exchange application processing runs in parallel. A readiness assessment at the start of the engagement produces a realistic calendar rather than an optimistic one."),
        ("Can a company outside the United States list on NYSE or NASDAQ?",
         "Yes — international companies list on U.S. exchanges routinely, but the listing is the visible half of the work; the structuring beneath it is the other half. A non-U.S. issuer needs a corporate structure the SEC and the exchange can accept, financial statements audited under acceptable standards, governance that satisfies exchange rules, and home-jurisdiction approvals completed in the right order. This is where Adamson Brothers' two segments meet: the cross-border law practice structures the company, and the advisory practice takes it to the exchange."),
    ]),
    ("Regulation A+ & issuer-driven offerings", [
        ("What is Regulation A+?",
         "Regulation A+ (Title IV of the JOBS Act) lets a company offer securities to the general public — accredited and non-accredited investors alike — with an SEC-qualified offering circular on Form 1-A instead of a full registration statement. Tier 2 allows up to $75 million in a rolling twelve-month period, preempts state blue-sky review, permits \"testing the waters\" before filing, and produces freely tradable securities. Paired with an exchange application, it is the \"mini-offering\": a public raise and a NASDAQ or NYSE listing in one coordinated process. The offering itself is issuer-driven and self-administered — the company conducts its own raise, with Adamson Brothers acting as advisor."),
        ("How much can a company raise under Regulation A+?",
         "Tier 2 of Regulation A+ permits up to $75 million in a rolling twelve-month period; Tier 1 permits up to $20 million but does not preempt state review, so serious raises are almost always Tier 2. There is no legal minimum, but the fixed costs of a Reg A+ — audit, legal, qualification, and marketing — mean the path is rarely efficient below roughly $4 million. The raise itself is issuer-driven and self-administered: the company conducts its own offering, and Adamson Brothers acts as advisor."),
        ("What is the difference between Regulation A+ and an S-1 registration?",
         "Regulation A+ qualifies an offering circular (Form 1-A) with two years of audited financials and suits public raises up to $75 million aimed at a broad investor base, while an S-1 is a full registration statement suited to larger raises, institutional audiences, or a pure direct listing with no concurrent raise. Reg A+ is limited to issuers organized in the U.S. or Canada and unavailable to most SEC-reporting companies; an S-1 has no such ceiling or eligibility limits. Which tool fits is the first structural question of an engagement."),
        ("Does Adamson Brothers arrange equity lines of credit (ELOCs)?",
         "Yes. For public companies that want committed capital available after listing, the firm structures the equity line of credit and refers the transaction to a non-affiliated institutional investor. As with every financing discussed on this site, the facility is issuer-driven and self-administered: the issuer negotiates and signs the purchase agreement with the investor directly, controls the timing and size of every drawdown, and Adamson Brothers acts as advisor. The documentation, typically a committed purchase agreement and a resale registration statement, is prepared with U.S.-admitted securities counsel."),
        ("Where do Regulation D and Regulation S fit?",
         "Regulation D Rules 506(b) and 506(c) cover private placements — 506(b) to accredited investors plus up to 35 sophisticated non-accredited investors without general solicitation, and 506(c) with public solicitation to verified accredited investors only — while Regulation S covers offshore offerings to non-U.S. investors. In practice these run alongside the public track: a Reg D round funds the runway to the listing, and a Reg S tranche brings in international investors, sequenced so the offerings do not trip over each other."),
    ]),
    ("Uplistings & alternative paths", [
        ("What is an uplisting from the OTC markets?",
         "An uplisting moves a company whose shares trade on the OTC markets (OTCQX, OTCQB, or Pink) onto a national exchange — NASDAQ or NYSE — where index funds, institutions, and margin lending become available. The work is a gap analysis against the exchange's quantitative and governance standards (price, float, shareholders, financial tests, board composition), then a managed campaign to close each gap, sometimes including a reverse split or a concurrent issuer-driven offering. Trading history on the OTC market is part of the exchange's review."),
        ("Which listing path is right for my company?",
         "It depends on three things: whether the company needs new capital, who its natural investors are, and how quickly it needs to be public. A company with liquidity needs but no capital needs points to a direct listing; a broad consumer following points to Regulation A+; institutional depth points to a conventional S-1 listing; and an existing OTC quote points to an uplisting. The first deliverable of every Adamson Brothers engagement is exactly this analysis — including, where honest, the answer that no path currently fits."),
    ]),
    ("The cross-border law practice", [
        ("What does the cross-border law practice cover?",
         "The firm's second segment is the international legal practice of founder Andy Altahawi — active since 1988 — covering cross-border M&A, international joint ventures, commercial contracts, international commercial arbitration (including Bermuda-form insurance and reinsurance disputes), corporate governance counsel, and the structuring of foreign issuers for compliant entry into U.S. capital markets. U.S. legal matters are always handled in co-counsel with U.S.-admitted securities attorneys."),
        ("Who provides the U.S. legal advice on an engagement?",
         "U.S.-admitted securities attorneys do — always. Mr. Altahawi is an international non-U.S. attorney; his U.S. role is listing advisory and consultancy, and wherever a matter touches U.S. law, the legal advice, filings, and opinions come from the U.S.-admitted attorneys with whom the firm works in co-counsel. The same discipline applies in every other jurisdiction: admitted counsel in every seat, one coordinated team."),
        ("Do law firms engage Adamson Brothers as co-counsel?",
         "Yes. U.S., European, and international law firms engage the practice as co-counsel when a client's transaction crosses into markets it knows — the U.S. listing strategy inside a European mandate, the MENA piece of an arbitration, or the structuring view in a multi-jurisdiction closing. Co-counsel inquiries begin with a conflicts check before any substance is discussed."),
    ]),
    ("The record", [
        ("Where can I verify Adamson Brothers' regulatory history?",
         "The firm's complete history as a FINRA-registered broker-dealer is public at FINRA BrokerCheck under CRD #46684, and the firm publishes its founder's complete four-decade record on the Record & Regulatory History page of this site, with links to the primary sources."),
    ]),
]


def faq_page_html():
    out = ['<p class="published-note">Plain answers on listings, issuer-driven offerings, and the practice</p>']
    out.append('<p>The questions companies, shareholders, and law firms actually ask — answered directly. '
               'For anything not covered here, <a href="/contact/">contact the firm</a>: every engagement '
               'begins with a confidential conversation.</p>')
    for title, items in FAQ:
        out.append('<h2>%s</h2>' % html.escape(title))
        for q, a in items:
            out.append('<details class="faq-item">\n<summary>%s</summary>\n<p>%s</p>\n</details>'
                       % (html.escape(q), a))
    out.append('<hr>\n<p>Still deciding? Start with <a href="/exchange-listing-advisory/">Exchange Listing '
               'Advisory</a>, read <a href="/our-story/">Our Story</a>, or <a href="/contact/">get in touch</a> '
               '— <a href="mailto:%s">%s</a> &middot; <a href="https://wa.me/19495292500">WhatsApp '
               '+1 949-529-2500</a>.</p>' % (EMAIL, EMAIL))
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Page content: loaded from the content/ directory (one HTML file per page).
# ---------------------------------------------------------------------------
def load_content(slug):
    if slug == "faq":
        return faq_page_html()
    with open(os.path.join(HERE, "content", slug + ".html"), encoding="utf-8") as f:
        raw = f.read()
    return raw.replace("/wp-content/themes/adamson-brothers/assets/img/", "/img/")


PAGES = [
    # slug, path (url dir, '' = root handled separately), title, hero kicker
    ("our-story", "our-story", "Our Story", "The Firm · Est. 1998"),
    ("andy-altahawi", "our-story/andy-altahawi", "Andy Altahawi — Full Profile", "Founder & CEO"),
    ("exchange-listing-advisory", "exchange-listing-advisory", "Exchange Listing Advisory", "Primary Practice · NYSE & NASDAQ"),
    ("direct-listings", "direct-listings", "Direct Listings — NYSE & NASDAQ", "Going Public Without an IPO"),
    ("regulation-a-going-public", "regulation-a-going-public", "Regulation A+ & Going Public", "The JOBS Act Mini-Offering"),
    ("uplistings", "uplistings", "Uplistings — OTC to NYSE & NASDAQ", "From OTC to a National Exchange"),
    ("cross-border-law", "cross-border-law", "Cross-Border Law Practice", "Second Segment · Since 1988"),
    ("record", "record", "Record and Regulatory History", "Regulatory · Primary Sources"),
    ("longfin-statement", "record/longfin-statement", "The Longfin Matter — Statement", "Regulatory · Statement"),
    ("sec-comments", "sec-comments", "Andy Altahawi Public SEC Comments on Certain Regulations in the Public Discourse", "Public Rulemaking Record"),
    ("faq", "faq", "Frequently Asked Questions", "Plain Answers"),
    ("gallery", "gallery", "Gallery — Andy Altahawi", "Photos & Brand Assets"),
    ("sitemap", "sitemap", "Sitemap", "Every Page on This Site"),
    ("contact", "contact", "Contact", "Confidential · Without Obligation"),
]

WIDE = {"gallery", "sec-comments"}

NAV = """
<nav id="site-nav" class="site-nav" aria-label="Primary">
<ul>
<li><a href="/">Home</a></li>
<li class="has-sub"><a href="/our-story/">About</a>
<ul>
<li><a href="/our-story/">Our Story</a></li>
<li><a href="/our-story/andy-altahawi/">Andy Altahawi — Full Profile</a></li>
</ul></li>
<li class="has-sub"><a href="/exchange-listing-advisory/">Exchange Listings</a>
<ul>
<li><a href="/exchange-listing-advisory/">Exchange Listing Advisory</a></li>
<li><a href="/direct-listings/">Direct Listings — NYSE &amp; NASDAQ</a></li>
<li><a href="/regulation-a-going-public/">Regulation A+ &amp; Going Public</a></li>
<li><a href="/uplistings/">Uplistings — OTC to NYSE &amp; NASDAQ</a></li>
</ul></li>
<li><a href="/cross-border-law/">Cross-Border Law</a></li>
<li class="has-sub"><a href="/record/">Regulatory</a>
<ul>
<li><a href="/record/">Record &amp; Regulatory History</a></li>
<li><a href="/sec-comments/">Public SEC Comments</a></li>
</ul></li>
<li><a href="/faq/">FAQ</a></li>
<li><a class="nav-cta" href="/contact/">Contact</a></li>
</ul>
</nav>"""

HEADER = """<div class="scroll-progress"></div>
<header class="site-header">
<div class="wrap">
<a class="brand" href="/">
<img class="brand-logo" src="/img/adamson-brothers-logo.png" alt="Adamson Brothers" width="103" height="48">
<span class="brand-name"><span class="brand-tag">Exchange Listing Advisory</span></span>
</a>
<button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">&#9776;<span class="screen-reader-text" style="position:absolute;left:-9999px;">Menu</span></button>
%s
</div>
</header>""" % NAV

FOOTER = """<footer class="site-footer">
<div class="wrap">
<div class="footer-grid">
<div class="footer-about">
<div class="footer-logo"><img src="/img/adamson-brothers-logo.png" alt="Adamson Brothers" width="129" height="60"></div>
<p>Adamson Brothers Corp. is an exchange listing advisory firm — not a broker-dealer — whose practice dates to 1998, when Adamson Brothers was founded in the New York metropolitan area as a FINRA-registered broker-dealer; that registration ended in 2007, and the firm was organized as a Wyoming corporation in 2024. NYSE and NASDAQ listing readiness, direct and conventional listings, issuer-driven Regulation A+ offerings, and uplistings — with an international cross-border law practice as its second segment. The firm's former broker-dealer registration (1998&ndash;2007) is public at <a href="https://brokercheck.finra.org/firm/summary/46684" target="_blank" rel="noopener">BrokerCheck (CRD #46684)</a>.</p>
</div>
<div>
<h4>Advisory</h4>
<ul>
<li><a href="/exchange-listing-advisory/">Exchange Listing Advisory</a></li>
<li><a href="/direct-listings/">Direct Listings — NYSE &amp; NASDAQ</a></li>
<li><a href="/regulation-a-going-public/">Regulation A+ &amp; Going Public</a></li>
<li><a href="/uplistings/">Uplistings — OTC to Exchange</a></li>
<li><a href="/cross-border-law/">Cross-Border Law Practice</a></li>
</ul>
</div>
<div>
<h4>The Firm</h4>
<ul>
<li><a href="/our-story/">Our Story</a></li>
<li><a href="/our-story/andy-altahawi/">Andy Altahawi — Full Profile</a></li>
<li><a href="/record/">Record &amp; Regulatory History</a></li>
<li><a href="/sec-comments/">Public SEC Comments</a></li>
<li><a href="/gallery/">Gallery — Andy Altahawi</a></li>
<li><a href="/faq/">FAQ</a></li>
<li><a href="/contact/">Contact</a></li>
</ul>
</div>
<div>
<h4>Contact &amp; Network</h4>
<ul>
<li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
<li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a></li>
<li><a href="https://www.directlylisted.com/" target="_blank" rel="noopener">directlylisted.com</a></li>
<li><a href="https://dpo.work/" target="_blank" rel="noopener">dpo.work</a></li>
<li><a href="https://andyaltahawi.com/" target="_blank" rel="noopener">andyaltahawi.com</a></li>
<li><a href="https://andyaltahawisec.com/" target="_blank" rel="noopener">andyaltahawisec.com</a></li>
<li><a href="https://andyaltahawiattorney.com/" target="_blank" rel="noopener">andyaltahawiattorney.com</a></li>
<li><a href="https://andyaltahawi-losangeles.com/" target="_blank" rel="noopener">andyaltahawi-losangeles.com</a></li>
<li><a href="http://andyaltahawilaw.com/" target="_blank" rel="noopener">andyaltahawilaw.com</a></li>
<li><a href="http://andyaltahawi.org/" target="_blank" rel="noopener">andyaltahawi.org</a></li>
<li><a href="https://andyaltahawifoundation.com/" target="_blank" rel="noopener">andyaltahawifoundation.com</a></li>
</ul>
</div>
</div>
<div class="footer-disclaimer">
<strong>Important message:</strong> Adamson Brothers Corp. is a Wyoming corporation providing exchange listing advisory and consulting services. It is <strong>not</strong> a registered broker-dealer, investment adviser, underwriter, law firm, or funding portal, and it does not offer or sell securities. Any fundraising discussed on this site is issuer-driven and self-administered — the issuer conducts its own offering, and Adamson Brothers acts solely as advisor. Its former broker-dealer registration ended in 2007; references to that era and to FINRA BrokerCheck on this site are historical. Andy Altahawi is an international non-U.S. attorney; guidance touching on U.S. legal matters is provided in coordination with affiliated U.S.-admitted securities attorneys. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.
</div>
<div class="footer-copy">
<span>&copy; 2026 Adamson Brothers Corp. &middot; Est. 1998 &middot; A Wyoming Corporation Since 2024 &middot; All rights reserved.</span>
<span><a href="https://brokercheck.finra.org/firm/summary/46684" target="_blank" rel="noopener">Former Broker-Dealer 1998&ndash;2007 — BrokerCheck CRD #46684</a> &nbsp;&middot;&nbsp; <a href="/record/">Regulatory History</a> &nbsp;&middot;&nbsp; <a href="/sitemap/">Sitemap</a></span>
</div>
</div>
</footer>
<div class="float-actions">
<a class="float-btn float-email" href="mailto:info@directlylisted.com" aria-label="Email info@directlylisted.com" title="Email info@directlylisted.com">
<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6.5l9 6.5 9-6.5"/></svg>
</a>
<a class="float-btn float-whatsapp" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">
<svg viewBox="0 0 32 32" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>
</a>
</div>
<script src="/js/main.js" defer></script>
</body>
</html>""".replace("{WA}", WA)

MESH = """<div class="mesh-band" aria-hidden="true">
<div class="mesh-blob mesh-a"></div>
<div class="mesh-blob mesh-b"></div>
<div class="mesh-blob mesh-c"></div>
<div class="mesh-blob mesh-d"></div>
</div>"""


def json_ld(slug, path):
    logo = BASE + "/img/adamson-brothers-logo.png"
    icon = BASE + "/img/favicon-512.png"
    graph = [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
         "name": SITE_NAME, "keywords": ", ".join(KEYWORDS)},
        {"@type": "Organization", "@id": BASE + "/#adamson-brothers",
         "name": "Adamson Brothers Corp.",
         "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue",
                     "addressLocality": "Cheyenne", "addressRegion": "WY",
                     "postalCode": "82001", "addressCountry": "US"},
         "alternateName": "Adamson Brothers", "url": BASE + "/", "logo": logo, "image": logo,
         "foundingDate": "1998",
         "description": "Exchange listing advisory firm — NYSE and NASDAQ direct and conventional listings, issuer-driven Regulation A+ offerings, and uplistings — with an international cross-border law practice as a second segment. Founded in the New York metropolitan area in 1998 as an SEC- and FINRA-registered broker-dealer (CRD #46684); organized as a Wyoming corporation in 2024.",
         "email": EMAIL, "telephone": "+1-949-529-2500",
         "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
         "sameAs": ["https://brokercheck.finra.org/firm/summary/46684"]},
        {"@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi",
         "name": "Andy Altahawi",
         "jobTitle": "Founder & CEO, Adamson Brothers Corp. — International Attorney (non-U.S.), Exchange Listing Advisor",
         "worksFor": {"@id": BASE + "/#adamson-brothers"},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                      {"@type": "CollegeOrUniversity", "name": "University of Szeged"}],
         "knowsAbout": ["NYSE direct listing", "NASDAQ direct listing", "Direct exchange listing",
                        "exchange listing advisory", "conventional exchange listings",
                        "uplisting from OTC markets", "issuer-driven Regulation A+ offerings", "Mini-Offering",
                        "Going public without an IPO", "Regulation D", "Regulation S", "S-1 registration",
                        "foreign issuer U.S. listings", "cross-border corporate structuring",
                        "international commercial arbitration", "co-counsel with U.S.-admitted attorneys"],
         "url": BASE + "/our-story/andy-altahawi/", "image": icon,
         "sameAs": ["https://x.com/andyaltahawi"]},
        {"@type": "ProfessionalService", "@id": BASE + "/#service",
         "name": "Adamson Brothers Corp. — Exchange Listing Advisory & Cross-Border Law",
         "description": "Exchange listing advisory for NYSE and NASDAQ — direct and conventional listings, issuer-driven Regulation A+ mini-offerings, and uplistings — with international cross-border legal counsel in co-counsel with U.S.-admitted attorneys.",
         "url": BASE + "/", "logo": logo, "image": logo, "email": EMAIL,
         "telephone": "+1-949-529-2500",
         "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
         "areaServed": [{"@type": "Country", "name": "United States"},
                        {"@type": "Country", "name": "United Kingdom"},
                        "Europe", "Middle East", "North Africa", "Asia-Pacific", "Worldwide"],
         "serviceType": ["Exchange Listing Advisory", "NYSE Direct Listings", "NASDAQ Direct Listings",
                         "Conventional Exchange Listings", "Issuer-Driven Regulation A+ Offerings",
                         "Mini-Offering Advisory", "OTC Uplisting Advisory", "Listing Readiness Assessment",
                         "S-1 Registration Support", "Equity Line of Credit (ELOC) Structuring & Referral",
                         "Cross-Border Legal Counsel",
                         "International Commercial Arbitration", "Cross-Border Corporate Structuring"]},
    ]
    if slug == "faq":
        entities = []
        for _, items in FAQ:
            for q, a in items:
                entities.append({"@type": "Question", "name": q,
                                 "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}})
        graph.append({"@type": "FAQPage", "@id": BASE + "/faq/#faq", "mainEntity": entities})
    if path:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
        parts = path.split("/")
        acc = ""
        titles = {p: t for s, p, t, k in PAGES}
        for i, part in enumerate(parts):
            acc = (acc + "/" + part) if acc else part
            crumbs.append({"@type": "ListItem", "position": i + 2,
                           "name": titles.get(acc, part.replace("-", " ").title()),
                           "item": BASE + "/" + acc + "/"})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def head(title, slug, path):
    desc = DESCRIPTIONS.get(slug if slug else "", DESCRIPTIONS[""])
    url = BASE + "/" + (path + "/" if path else "")
    canonical = url
    if slug == "record":
        canonical = "https://andyaltahawi.com/record/"
    elif slug == "longfin-statement":
        canonical = "https://andyaltahawi.com/record/longfin-statement/"
    full_title = title if not path else "%s | Adamson Brothers Corp." % title
    e = lambda s: html.escape(s, quote=True)
    return """<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<link rel="canonical" href="%s">
<meta name="theme-color" content="#1c1e54">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/img/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%s">
<meta name="twitter:description" content="%s">
<meta name="twitter:image" content="%s/img/og-card.png">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="shortcut icon" href="/img/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">%s</script>
</head>
<body>
""" % (e(full_title), e(desc), e(", ".join(KEYWORDS)), e(canonical), e(SITE_NAME), e(full_title),
       e(desc), e(url), BASE, e(full_title), e(desc), BASE, json_ld(slug, path))


def inner_page(slug, path, title, kicker):
    content = load_content(slug)
    entry_class = "entry entry-wide" if slug in WIDE else "entry"
    if slug == "contact":
        body = contact_body(content, title, kicker)
    else:
        body = """%s
<section class="page-hero">
%s
<div class="wrap">
<span class="kicker">%s</span>
<h1>%s</h1>
</div>
</section>
<section class="page-body">
<div class="wrap">
<div class="%s">
%s
</div>
</div>
</section>
""" % (HEADER, MESH, html.escape(kicker), html.escape(title), entry_class, content)
    return head(title, slug, path) + body + FOOTER


def contact_body(content, title, kicker):
    tpl = """%s
<section class="page-hero">
%s
<div class="wrap">
<span class="kicker">%s</span>
<h1>%s</h1>
</div>
</section>
<section class="page-body">
<div class="wrap">
<div class="contact-grid">
<div class="contact-form">
<div class="form-sent" id="form-note" style="display:none;">Your email draft has been opened in your mail app — press send there, and Adamson Brothers will respond promptly. You can also write directly to info@directlylisted.com.</div>
<div class="entry" style="margin-bottom:6px;">%s</div>
<form id="contact-form" method="post" action="#">
<p class="hp-field" aria-hidden="true"><label>Website<input type="text" name="ab_website" tabindex="-1" autocomplete="off"></label></p>
<div class="row">
<div><label for="ab-first">First name *</label><input id="ab-first" type="text" name="ab_first" required></div>
<div><label for="ab-last">Last name</label><input id="ab-last" type="text" name="ab_last"></div>
</div>
<div class="row">
<div><label for="ab-email">Email *</label><input id="ab-email" type="email" name="ab_email" required></div>
<div><label for="ab-phone">Phone / WhatsApp</label><input id="ab-phone" type="tel" name="ab_phone"></div>
</div>
<label for="ab-company">Company</label><input id="ab-company" type="text" name="ab_company">
<label for="ab-message">How can we help? *</label><textarea id="ab-message" name="ab_message" rows="6" required></textarea>
<button type="submit" class="btn btn-primary">Send Message</button>
</form>
</div>
<aside class="contact-aside">
<div class="card"><h3>Direct lines</h3><p><strong>Email:</strong> <a href="mailto:info@directlylisted.com">info@directlylisted.com</a><br><strong>WhatsApp:</strong> <a href="{WA}" target="_blank" rel="noopener">+1 949-529-2500</a></p></div>
<div class="card"><h3>For issuers</h3><p>A sentence or two about your company, its jurisdictions, whether financials are audited, and the objective — a NYSE or NASDAQ listing, a Regulation A+ raise, or an uplisting. That is enough for a first conversation.</p></div>
<div class="card"><h3>For law firms</h3><p>Cross-border co-counsel inquiries are welcome: describe the matter's jurisdictions and posture, and where the U.S. capital markets piece sits. Conflicts are checked before any substance is discussed.</p></div>
</aside>
</div>
</div>
</section>
""" % (HEADER, MESH, html.escape(kicker), html.escape(title), content)
    return tpl.replace("{WA}", WA)


def home_page():
    body = HEADER + load_content("home")
    return head(SITE_NAME + " | NYSE & NASDAQ Listings", "", "") + body + FOOTER


def write(rel, text):
    dest = os.path.join(SITE, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", rel)


def main():
    write("index.html", home_page())
    for slug, path, title, kicker in PAGES:
        write(path + "/index.html", inner_page(slug, path, title, kicker))
    # 404
    body = """%s
<section class="page-hero">
%s
<div class="wrap"><span class="kicker">404</span><h1>Page not found</h1></div>
</section>
<section class="page-body"><div class="wrap"><div class="entry">
<p>The page you are looking for does not exist or has moved. Start again from the <a href="/">home page</a>, browse the <a href="/sitemap/">sitemap</a>, or <a href="/contact/">contact the firm</a>.</p>
</div></div></section>
""" % (HEADER, MESH)
    write("404.html", head("Page Not Found", "", "404") + body + FOOTER)

    # sitemap.xml + wp-sitemap.xml alias (old GSC submissions)
    urls = [BASE + "/"] + [BASE + "/" + p + "/" for _, p, _, _ in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("<url><loc>%s</loc></url>" % u)
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("wp-sitemap.xml", "\n".join(sm) + "\n")

    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    print("done:", 1 + len(PAGES) + 4, "files")


if __name__ == "__main__":
    main()

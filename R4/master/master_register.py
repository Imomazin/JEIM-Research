"""Flow Register applications (13 arrangements) and proposition evidence matrix."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from master_coding import C  # noqa: E402

REQ = [
    ('R1', 'PUR', 'Recipient use of source data limited to agreed purposes'),
    ('R2', 'DER', 'Purpose limits reach derived data and trained models'),
    ('R3', 'ONW', 'Obligations bind onward recipients and their processors'),
    ('R4', 'VER', 'Source can verify use by the recipient and onward recipients'),
    ('R5', 'ENF', 'Source holds a remedy specific to the recipient\'s use'),
    ('R6', 'PTM', 'Use and retention after termination bounded'),
    ('R7', 'COM', 'Source\'s commercial position protected against the recipient'),
]
DESIGN = {
    'Restrictive': 'Satisfied in contractual design',
    'Qualified': 'Partially satisfied',
    'Permissive': 'Not applicable by agreement',
    'Silent': 'Indeterminate',
    'Indeterminate': 'Indeterminate',
    'Outside scope': 'Not applicable',
    'No flow': 'Not applicable',
}

# manufacturer arrangements: requirements protect the customer as source (inbound direction)
MFR_APPS = [
    ('FR01', 'Komatsu telematics', 'S-KOM'),
    ('FR02', 'ABB data licence', 'S-ABBL'),
    ('FR03', 'ABB Digital Powertrain monitoring', 'S-ABBDP'),
    ('FR04', 'ABB My Control System', 'S-ABBMC'),
    ('FR05', 'Sandvik digital services', 'S-SAN'),
    ('FR06', 'Kalmar data annex', 'S-KALA'),
    ('FR07', 'BAUER related services', 'S-BAU'),
    ('FR08', 'Dürr SOMAC', 'S-DUR'),
    ('FR09', 'idealworks robots', 'S-IDW'),
    ('FR14', 'BHS corrugator data licence', 'S-BHS'),
    ('FR15', 'MAN vehicle data licence', 'S-MAN104'),
    ('FR16', 'Tedd Engineering (MPP) data agreement', 'S-MPP'),
]

# ecosystem applications: requirements protect the provider of each exchange (role-based)
ECO_APPS = {
    'FR10': ('Catena-X demand and capacity management', 'S-DCM; S-DCMBP; S-CXDEG25; S-CX0152; S-CXONB', [
        ('Satisfied in contractual design', 'DEG 2.2; CX-0152 mandatory purpose constraint in every policy', 'Purpose carried in machine-readable policy; usage policies not technically enforced (EDC, 2023 guide)'),
        ('Indeterminate', 'Not addressed in DEG, CX-0152 or KIT', 'Not stated'),
        ('Satisfied in contractual design', 'DEG 2.1, 2.2 one-up/one-down', 'Not stated'),
        ('Indeterminate', 'No audit or monitoring right', 'EDC logs exchange steps and stores contract snapshots on both sides; no record of use'),
        ('Partially satisfied', 'DEG 2025 2.6 governing law and venue at provider\'s seat', 'Access policy can refuse release before transfer'),
        ('Indeterminate', 'Return or deletion left as placeholder (DEG 2.4)', 'Not stated'),
        ('Indeterminate', 'Not addressed', 'None'),
    ], 'Specification only (E/F); no implementation record for this use case'),
    'FR11': ('Catena-X battery pass (supplier to Henkel)', 'S-HNK; S-CXDEG25', [
        ('Supported by technical capability', 'Supplier sets usage purpose in contract definition', 'Supplier-defined access (BPN) and usage policies; access enforced at release'),
        ('Indeterminate', 'Not addressed', 'None stated'),
        ('Satisfied in contractual design', 'DEG 2.1, 2.2', 'None stated'),
        ('Indeterminate', 'Not addressed', 'Feedback notification from Henkel confirms processing only'),
        ('Partially satisfied', 'DEG 2.6', 'None stated'),
        ('Indeterminate', 'Not addressed', 'None stated'),
        ('Indeterminate', 'Not addressed', 'None'),
    ], 'User guide (E); no implementation record'),
    'FR12': ('Catena-X quality management (BMW fleet data to suppliers)', 'S-CXQM; S-CX0123; S-CXDEG25', [
        ('Satisfied in contractual design', 'Resolved: CX-0123 2.1.3 mandatory framework agreement and purpose; DEG 2.2', 'Each partner reported to retain control'),
        ('Indeterminate', 'Not addressed in CX-0123 or DEG', 'Not stated'),
        ('Satisfied in contractual design', 'Resolved: DEG 2.1, 2.2 one-up/one-down', 'Not stated'),
        ('Indeterminate', 'No audit right in CX-0123 or DEG; CABs assess conformance, not use', 'Not stated'),
        ('Partially satisfied', 'Resolved: DEG 2025 2.6 law and venue', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
    ], 'Exchange reported operational by the association (B); governance terms not published'),
    'FR13': ('Smart Connected Supplier Network', 'S-SCSN', [
        ('Indeterminate', 'Agreements chaired by foundation; content not published', 'IDS connectors'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published; further search found no published agreement', 'Foundation runs broker, certificate authority and token service'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published', 'Not stated'),
    ], 'Network reported live by the association (B); governance terms not published'),
}

TECH_INBOUND = {
    ('S-ABBMC', 'R3'): 'Licensed APIs to named platforms',
}


def applications():
    rows = []
    for fr, name, doc in MFR_APPS:
        for rid, dim, text in REQ:
            cat, loc, why = C[(doc, 'IN')][dim]
            rows.append([fr, name, 'Manufacturer-hosted' if doc != 'S-DUR' else 'Customer-hosted', 'Customer as source', rid, text,
                         DESIGN[cat], f'{cat}: {why}', loc, TECH_INBOUND.get((doc, rid), 'Not stated'),
                         'None found', 'None found', doc])
    for fr, (name, docs, cells, impl) in ECO_APPS.items():
        for (rid, dim, text), (status, basis, tech) in zip(REQ, cells):
            rows.append([fr, name, 'Ecosystem role-based', 'Provider of each exchange', rid, text,
                         status, basis, '', tech, impl, 'None found', docs])
    return rows


HEADER = ['Application', 'Arrangement', 'Configuration', 'Protected party', 'Requirement', 'Requirement text',
          'Status', 'Basis in document', 'Locator', 'Technical capability', 'Implementation evidence',
          'Compliance evidence', 'Sources']

PROPOSITIONS = [
    ('P1', 'Core', 'Obligations protecting the party that hosts data and drafts terms are more completely specified, propagated, verified and enforced than obligations protecting the source',
     'Contracts and terms (9 arrangements): host stronger in 29 of 43 paired comparisons, source in 7. Silent cells excluded (all arrangements): 14, 5, 3',
     'Notices (5 arrangements): 4, 13, 10, explained by Art. 3 disclosure duties, scope and selection; BHS licence against the pattern (2 host, 3 source); Kalmar annex s. 10 protects user commercial position',
     'Supported within setting (contracts); not supported (notices)', 'Pooled count (33, 20, 17) descriptive only'),
    ('P2a', 'Written rights', 'Verification and enforcement rights are more unequal than specification',
     'Inbound written verification rights 0 of 11; outbound 6 of 13; verification pairs 4, 6, 0; inbound remedies complaint or dispute only (5 of 11), outbound specific remedies 7 of 13; Commission template shows the same verification pattern',
     'Purpose limitation pairs 1, 2, 7 favour the source because notices disclose purposes; enforcement pairs 5, 2, 3',
     'Supported within setting (verification); partially supported (enforcement)', 'Written terms only'),
    ('P2b', 'Evidence and capacity', 'Verification requires access to evidence of use at the holder of the copy',
     'Logs held by the manufacturer without user access (ABB, Kalmar notices); connectors record exchange steps, not use; usage policies not technically enforceable (Catena-X 2023)',
     'No source reports enforcement or compliance; one connector documentation describes logging that grants access on failure, which is implementation-specific',
     'Consistent; actual enforcement and compliance not assessed', 'Technical evidence is documentation, not deployment'),
    ('P3', 'Derivatives', 'Derived data and trained models attenuate source-protective obligations more than host-protective obligations',
     'Host derived use permissive in 7 groups; counterparty restricted in 5; pairs 6, 3, 0; Commission template permits holder derived use if non-identifying',
     'Notices and ecosystem rules silent on derived data', 'Supported within setting', 'Written derivative rights only'),
    ('P4a', 'Propagation', 'Host-protective obligations travel through one standard instrument',
     'Onward pairs 7, 2, 2; ABB licence, Kalmar annex and MAN EULA pass with the asset; source-protective flow-down one tier or reasonable efforts',
     'Commission template binds holder third parties; BAUER limits third parties to user-agreed use', 'Partially supported', ''),
    ('P4b', 'Amendment', 'Host-protective terms adapt through unilateral amendment',
     'None', 'MAN EULA 1.0.2 (June 2025) and 1.0.4 (May 2026): no change detected; no amendment clause in either; different national renditions',
     'Not assessed', 'Needs dated versions in one rendition'),
    ('B1', 'Boundary: no flow to host', 'Asymmetry absent where no data reach the host', 'Dürr SOMAC stores data locally; manufacturer states it is not data owner', 'None', 'Consistent', 'One case'),
    ('B2', 'Boundary: symmetric statute', 'Asymmetry weaker where statute imposes the same duty in both directions', 'BAUER terms mirror Data Act third-party conditions and are stronger inbound', 'None', 'Consistent', 'One case; alternative reading: thin notice'),
    ('B3', 'Boundary: negotiated terms', 'Asymmetry weaker under negotiated terms with countervailing power', 'No negotiated agreement published; modular production document reports negotiated access models without terms', '', 'Not assessed', 'Needs non-public agreements'),
    ('B4', 'Boundary: role-based rulebook', 'Asymmetry absent under a rulebook binding all roles', 'Catena-X governance and CX-0123 bind whichever party consumes; quality and DCM data flow both ways under the same policies', 'Verification of use absent in both directions', 'Consistent (specified obligations equalised)', 'Specifications only'),
    ('B5', 'Boundary: source-controlled enforcement point', 'Asymmetry weaker where the source controls an enforcement point at the recipient', 'Provider access policies checked before release; supplier sets policies in battery-pass exchange', 'Usage policies not technically enforced after receipt (Catena-X 2023); IDS position paper: obligations require a trusted receiving system', 'Partially supported', 'Control at release only'),
]
PROP_HEADER = ['Proposition', 'Label', 'Statement', 'Evidence for', 'Evidence against or qualifying', 'Classification', 'Scope note']

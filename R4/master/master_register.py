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
]

# ecosystem applications: requirements protect the provider of each exchange (role-based)
ECO_APPS = {
    'FR10': ('Catena-X demand and capacity management', 'S-DCM; S-CXDEG25; S-CX0152; S-IDS6', [
        ('Satisfied in contractual design; supported by technical capability', 'DEG 2.2; CX-0152 mandatory purpose constraint in every policy', 'Constraint expressed in machine-readable policy; technical enforcement of use not stated'),
        ('Indeterminate', 'Not addressed in DEG, CX-0152 or KIT', 'No derived-data policy class supported (IDS v6)'),
        ('Satisfied in contractual design', 'DEG 2.1, 2.2 one-up/one-down', '"Attach policy when distributing" not supported (IDS v6 class 19)'),
        ('Indeterminate', 'No audit or monitoring right', 'Logging and notification available but fail open (IDS v6)'),
        ('Partially satisfied', 'DEG 2025 2.6 governing law and venue at provider\'s seat', 'Provision can be refused before transfer only'),
        ('Indeterminate', 'Return or deletion left as placeholder (DEG 2.4)', 'Usage-until-deletion pattern available, not mandated'),
        ('Indeterminate', 'Not addressed', 'None'),
    ], 'Specification only (E/F); no implementation record for this use case'),
    'FR11': ('Catena-X battery pass (supplier to Henkel)', 'S-HNK; S-CXDEG25', [
        ('Supported by technical capability', 'Supplier sets usage purpose in contract definition', 'Supplier-defined access (BPN) and usage policies'),
        ('Indeterminate', 'Not addressed', 'None stated'),
        ('Satisfied in contractual design', 'DEG 2.1, 2.2', 'None stated'),
        ('Indeterminate', 'Not addressed', 'Feedback notification from Henkel confirms processing only'),
        ('Partially satisfied', 'DEG 2.6', 'None stated'),
        ('Indeterminate', 'Not addressed', 'None stated'),
        ('Indeterminate', 'Not addressed', 'None'),
    ], 'User guide (E); no implementation record'),
    'FR12': ('Catena-X quality management (BMW fleet data to suppliers)', 'S-CXQM', [
        ('Indeterminate', 'Terms not published', 'Each partner reported to retain control'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
        ('Indeterminate', 'Terms not published', 'Not stated'),
    ], 'Exchange reported operational by the association (B); governance terms not published'),
    'FR13': ('Smart Connected Supplier Network', 'S-SCSN', [
        ('Indeterminate', 'Agreements chaired by foundation; content not published', 'IDS connectors'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published', 'Not stated'),
        ('Indeterminate', 'Not published', 'Foundation runs broker, certificate authority and token service'),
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
    ('P1', 'Core', 'Obligations protecting the party that hosts data and drafts terms are more completely specified, propagated, verified and enforced than obligations protecting the originating source',
     'Contracts and terms: outbound stronger in 17 of 22 paired comparisons, inbound in 1. All arrangements: 21 outbound, 11 inbound, 17 equal. Silent cells excluded: 8 outbound, 1 inbound',
     'BAUER notice stronger inbound on 4 of 7 dimensions; ABB notices lean inbound because they describe ABB purposes and say nothing on user restrictions; Kalmar annex s. 10 protects user commercial position',
     'Partially supported', 'Supported within setting for contracts and terms; not for short statutory notices'),
    ('P2', 'Observability', 'The asymmetry is larger for verification and enforcement than for specification',
     'No inbound verification right in 8 arrangements governing that direction; outbound in 5 of 10. Inbound enforcement only statutory complaint or dispute route (3 of 8); outbound specific remedies in 5 of 10. Verification paired: 3 outbound stronger, 4 equal, none inbound',
     'Purpose limitation shows inbound stronger in 4 of 7 pairs, so specification is not uniformly favourable to the host; in ecosystem rules verification is absent in both directions',
     'Supported within setting', 'Verification gap holds in every manufacturer arrangement read'),
    ('P3', 'Transformation', 'Derived data and trained models attenuate source-protective obligations more than host-protective obligations',
     'Host derived use permissive in Komatsu, ABB licence, Sandvik and Kalmar annex; counterparty derived use restricted in Volvo Trucks, Sandvik, Kalmar and Caterpillar. Derived-data pairs: 3 outbound stronger, 3 equal, none inbound',
     'ABB notices and BAUER silent on derived data; ecosystem rules silent on derived data in both directions',
     'Consistent', 'Small number of pairs; silence in notices'),
    ('P4', 'Propagation and amendment', 'Host-protective obligations propagate through one standard instrument and adapt by unilateral amendment, while source-protective obligations depend on recipient-by-recipient terms',
     'Host-protective flow-down by standard instrument: ABB licence passes to subsequent owner (1.4), Kalmar annex passes to end customer (8) and transferee (24), Volvo Trucks binds every further handler (2.9). Source-protective flow-down: one tier (Komatsu 4.8) or reasonable efforts (Sandvik 13.1(c)). Onward-transfer pairs: 5 outbound stronger, 2 equal, 1 inbound',
     'Amendment not observable: Komatsu serves one version; Catena-X governance changed between 2024 and 2025 in a role-based way (venue at provider seat)',
     'Partially supported', 'Propagation supported within setting; amendment component not assessed'),
    ('B1', 'Boundary: no flow to host', 'Asymmetry absent where no data reach the host', 'Dürr SOMAC stores data locally; manufacturer states it is not data owner', 'None', 'Consistent', 'One case'),
    ('B2', 'Boundary: symmetric statute', 'Asymmetry weaker where statute imposes the same duty in both directions', 'BAUER terms mirror Data Act third-party conditions and are stronger inbound', 'None', 'Consistent', 'One case; alternative reading: thin notice'),
    ('B3', 'Boundary: negotiated terms', 'Asymmetry weaker under negotiated terms with countervailing power', 'No negotiated agreement available', '', 'Not assessed', 'Needs non-public agreements'),
    ('B4', 'Boundary: shared rulebook', 'Asymmetry absent under a rulebook binding all roles', 'Catena-X governance binds whichever party consumes; DCM uses the same policies for demand and capacity flowing in opposite directions', 'Verification and enforcement absent in both directions: symmetric weakness, not symmetric strength', 'Consistent', 'Specifications only; no implementation record'),
    ('B5', 'Boundary: source-controlled enforcement point', 'Asymmetry weaker where the source controls an enforcement point at the recipient', 'Provider checks access and some usage policies before provision (IDS v6); supplier sets policies in battery-pass exchange', 'Usage checks run in the consumer\'s connector; logging and notification fail open; no class for policies attached on onward transfer', 'Partially supported', 'Control at provision only'),
]
PROP_HEADER = ['Proposition', 'Label', 'Statement', 'Evidence for', 'Evidence against or qualifying', 'Classification', 'Scope note']

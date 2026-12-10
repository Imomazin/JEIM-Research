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
    from master_corrections import FR_FIXES, TECH_QUALIFIER
    rows = []
    for fr, name, doc in MFR_APPS:
        for rid, dim, text in REQ:
            cat, loc, why = C[(doc, 'IN')][dim]
            rows.append([fr, name, 'Manufacturer-hosted' if doc != 'S-DUR' else 'Customer-hosted', 'Customer as source', rid, text,
                         DESIGN[cat], f'{cat}: {why}', loc, TECH_INBOUND.get((doc, rid), 'Not stated'),
                         'None found', 'None found', doc])
    for fr, (name, docs, cells, impl) in ECO_APPS.items():
        for (rid, dim, text), (status, basis, tech) in zip(REQ, cells):
            if (fr, rid) in FR_FIXES:
                status, basis, tech = FR_FIXES[(fr, rid)]
            rows.append([fr, name, 'Ecosystem role-based', 'Provider of each exchange', rid, text,
                         status, basis, '', tech, impl, 'None found', docs])
    for r in rows:
        r.append(TECH_QUALIFIER.get((r[0], r[4]), ''))
    return rows


HEADER = ['Application', 'Arrangement', 'Configuration', 'Protected party', 'Requirement', 'Requirement text',
          'Status', 'Basis in document', 'Locator', 'Technical capability', 'Implementation evidence',
          'Compliance evidence', 'Sources', 'Technical capability qualifier']

PROPOSITIONS = [
    ('P1', 'Core', 'Within standard-form contractual arrangements drafted by the data holder, written provisions protecting the holder are expected to be more complete than provisions protecting the originating source across comparable governance dimensions',
     'Contracts and terms (9 arrangements): host stronger in 29 of 43 paired comparisons, source in 7',
     'BHS licence against the pattern (2 host, 3 source); Kalmar annex s. 10 protects user commercial position. Notices (outside the scope of P1): 4, 13, 10, explained by Art. 3(2)-(3) disclosure duties, scope and selection',
     'Supported within setting (contracts)', 'Pooled count (33, 20, 17) descriptive only; notices reported as a contrasting pattern'),
    ('P2a', 'Written rights', 'Written verification and enforcement rights differ systematically by direction of transfer',
     'Written verification rights: inbound 0 of 11, outbound 6 of 13 (prevalence measure). Contract verification pairs 4, 2, 0. Inbound remedies complaint or dispute only (5 of 11); outbound remedies 7 of 13',
     'On the paired measure derived data (6, 0, 0) and post-termination (6, 0, 0) are at least as one-sided as verification; outbound rights serve entitlement, trade-secret, licence-compliance and use-verification purposes (1 of 6 verifies data use directly); statutory trade-secret duties (Arts 4(6), 5(9)) shape some',
     'Supported within setting for written verification rights; partially supported for enforcement rights', 'Written terms only; no observed implementation'),
    ('P2b', 'Evidence and capacity', 'The ability to exercise these rights depends on access to credible evidence of use at the holder of the copy',
     'Notices list logs among data held without stating any user right to inspect records of the holder use (ABB, Kalmar); connectors record exchange steps, not use; usage policies not technically enforceable (Catena-X 2023)',
     'Kalmar notice gives general access to Data by ticket; no source reports enforcement or compliance; one connector documentation describes logging that grants access on failure, which is implementation-specific',
     'Consistent; actual enforcement and compliance not assessed', 'Technical evidence is documentation, not deployment'),
    ('P3', 'Derivatives', 'Contractual provisions on derived information and trained models are expected to preserve host-protective obligations more explicitly than source-protective obligations, creating conditions for downstream obligation attenuation',
     'Contracts: derived-data pairs 6, 0, 0; host derived use permissive in 7 groups; counterparty restricted in 5',
     'Notice pairs 0, 3, 0; ecosystem rules silent on derived data in both directions',
     'Supported within contractual design; actual downstream obligation attenuation not established', 'Written derivative rights only'),
    ('P4a', 'Propagation', 'Host-protective obligations are specified to travel through one standard instrument',
     'Contracts: onward pairs 5, 1, 1; ABB licence, Kalmar annex and MAN EULA carry terms to successors of the asset',
     'Notice pairs 2, 1, 1; succession clauses differ from holder-to-third-party flow-down; several onward restrictions implement statutory duties (Arts 4(14), 5(9), 6(2)); no transmission, implementation or compliance observed',
     'Partially supported in contractual design', 'Statutory role allocation is a competing explanation'),
    ('P4b', 'Amendment', 'Host-protective terms are subject to unilateral amendment authority through which they can be adapted',
     'Unilateral amendment or alteration authority in Komatsu Art. 7.1 (data specifications and access), Volvo Trucks cl. 1.5, Kalmar s. 21 and 30, Tedd Engineering s. 9.3',
     'MAN EULA 1.0.2 and 1.0.4: no amendment clause, no substantive change detected; no exercise of amendment authority observed',
     'Partially supported in contractual design; actual adaptation not established', ''),
    ('B1', 'Boundary: no flow to host', 'Asymmetry absent where no data reach the host', 'Dürr SOMAC stores data locally; manufacturer states it is not data owner', 'None', 'Consistent', 'One case'),
    ('B2', 'Boundary: symmetric statute', 'Asymmetry weaker where statute imposes the same duty in both directions', 'No verified case', 'BAUER notice states no duty applying equally to BAUER and users', 'Not assessed', 'Earlier attribution to BAUER withdrawn'),
    ('B3', 'Boundary: negotiated terms', 'Asymmetry weaker under negotiated terms with countervailing power', 'No negotiated agreement published; modular production document reports negotiated access models without terms', '', 'Not assessed', 'Needs non-public agreements'),
    ('B4', 'Boundary: role-based rulebook', 'Asymmetry absent under a rulebook binding all roles', 'Catena-X governance and CX-0123 bind whichever party consumes; quality and DCM data flow both ways under the same policies', 'Verification of use absent in both directions', 'Consistent (specified obligations equalised)', 'Specifications only'),
    ('B5', 'Boundary: source-controlled enforcement point', 'Asymmetry weaker where the source controls an enforcement point at the recipient', 'Provider access policies checked before release; supplier sets policies in battery-pass exchange', 'Usage policies not technically enforced after receipt (Catena-X 2023); IDS position paper: obligations require a trusted receiving system', 'Partially supported', 'Control at release only'),
]
PROP_HEADER = ['Proposition', 'Label', 'Statement', 'Evidence for', 'Evidence against or qualifying', 'Classification', 'Scope note']

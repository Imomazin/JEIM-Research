"""Direction-specific coding (Table D, dimension level) for the master database.

Directions: IN = data from the customer's asset to the manufacturer and onwards (protects the source);
OUT = data from the data holder to the user and user-designated recipients (protects the data holder);
ROLE = ecosystem rule that applies to whichever party provides or consumes (no organisational direction).
Categories: Restrictive, Qualified, Silent, Permissive, Indeterminate, Outside scope, No flow.
Each cell: (category, locator, justification). Subcategory fields follow per direction.
"""
DIMS = ['PUR', 'DER', 'ONW', 'VER', 'ENF', 'PTM', 'COM']

C = {}  # (doc, direction) -> dict(dim -> (cat, loc, why))


def code(doc, d, **cells):
    C[(doc, d)] = {k: tuple(v) for k, v in cells.items()}


OS = ('Outside scope', '', 'Document does not govern this direction')
NF = ('No flow', '', 'No data travel in this direction')

# ---- Komatsu
code('S-KOM', 'IN',
     PUR=('Qualified', '4.5', 'Enumerated purposes for Komatsu, affiliates and dealers include product development and AI'),
     DER=('Permissive', '4.5(f)', 'Aggregated, inferred or derived data for any lawful purpose, including sale, if non-identifying'),
     ONW=('Qualified', '4.8; 4.9', 'Third parties bound to 4.5 purposes one tier; processors permitted, no flow-down found'),
     VER=('Silent', 'Whole document', 'No customer audit, record or reporting right found'),
     ENF=('Silent', 'Whole document', 'No remedy specific to Komatsu use found'),
     PTM=('Permissive', '11.3; 11.5', 'Retention ten years after termination; accrued rights survive'),
     COM=('Restrictive', '5.1', 'Komatsu undertakes not to derive insights about customer economic situation'))
code('S-KOM', 'OUT',
     PUR=('Permissive', '4.1', 'Customer may use telematics data for any lawful purpose'),
     DER=('Qualified', '5.2', 'Insights about Komatsu and competing uses of Komatsu data barred; other derivation open'),
     ONW=('Qualified', '4.2; 6.3', 'Customer must inform Komatsu before sharing; technical protection measures not to be removed'),
     VER=('Restrictive', 'Art. 8', 'Komatsu audit right on reasonable doubt, five business days notice'),
     ENF=('Restrictive', '11.4(a)', 'Erasure of Komatsu data after breach'),
     PTM=('Qualified', '11.4', 'Erasure duties tied to breach'),
     COM=('Restrictive', '5.2', 'Competing products and insights about Komatsu barred'))
# ---- Volvo Trucks
code('S-VTR', 'IN', **{d: OS for d in DIMS})
code('S-VTR', 'OUT',
     PUR=('Restrictive', '2.4; Annex 1 1.8(iv)', 'Agreed purposes only'),
     DER=('Restrictive', '2.5', 'Derived data barred from competing products and insights about Volvo'),
     ONW=('Restrictive', '2.7; 2.9', 'Further handlers bound to terms no less strict; user fully liable'),
     VER=('Qualified', '2.6', 'Documentation on request; no audit clause'),
     ENF=('Restrictive', '6.2; 9.2', 'Termination for breach; arbitration'),
     PTM=('Qualified', '7.4', 'Access ceases; trade-secret duties survive; no deletion clause'),
     COM=('Restrictive', '2.5; 6.1(iv)', 'Competing products barred'))
# ---- ABB licence
code('S-ABBL', 'IN',
     PUR=('Permissive', '1.1', 'Licence for development and improvement including AI'),
     DER=('Permissive', '1.1', 'Use, copy, modify, enhance; AI development'),
     ONW=('Permissive', '1.1', 'Sublicensable through multiple tiers'),
     VER=('Silent', 'Whole document', 'No customer audit right'),
     ENF=('Qualified', '1.5', 'Dispute mechanism; Data Act complaint route preserved'),
     PTM=('Permissive', '1.3', 'ABB rights over pre-termination data survive'),
     COM=('Silent', 'Whole document', 'No protection of customer commercial position'))
code('S-ABBL', 'OUT',
     PUR=OS, DER=OS,
     ONW=('Restrictive', '1.4', 'Customer must pass ABB licence to subsequent owner; indemnity'),
     VER=OS, ENF=OS, PTM=OS, COM=OS)
# ---- ABB Digital Powertrain notice
code('S-ABBDP', 'IN',
     PUR=('Qualified', 'Notice 1', 'Research, development and improvement including AI-based solutions'),
     DER=('Indeterminate', 'Notice 1', 'Derived data not addressed; product data deferred to separate notices'),
     ONW=('Silent', 'Notice 2', 'Disclosure listed as N/A; ABB subsidiaries process; no binding terms stated'),
     VER=('Silent', 'Notice 4', 'ABB holds user and upload logs; no user right'),
     ENF=('Qualified', 'Notice 6', 'Statutory complaint only'),
     PTM=('Qualified', 'Notice 5', 'Related service data retained one year'),
     COM=('Silent', 'Notice 3', 'Not addressed'))
code('S-ABBDP', 'OUT',
     PUR=('Silent', 'Notice 2-3', 'No restriction on user stated'),
     DER=('Silent', 'Notice 3', 'Not addressed'),
     ONW=('Silent', 'Notice 2', 'Third-party requests by email; conditions not stated'),
     VER=('Silent', 'Notice 4', 'Not addressed'),
     ENF=('Silent', 'Notice 6', 'Not addressed'),
     PTM=('Silent', 'Notice 5', 'Not addressed'),
     COM=('Silent', 'Notice 3', 'Trade secrets N/A'))
# ---- ABB My Control System notice
code('S-ABBMC', 'IN',
     PUR=('Qualified', 'Notice 1', 'Lifecycle, cybersecurity, fleet and AI-based support management'),
     DER=('Silent', 'Notice 1', 'Derived data not addressed'),
     ONW=('Silent', 'Notice 2', 'Disclosure to ServIS, Snowflake and Salesforce via APIs; recipient terms not stated'),
     VER=('Silent', 'Notice 4', 'Not addressed'),
     ENF=('Silent', 'Notice 6', 'No dispute or complaint procedure stated'),
     PTM=('Qualified', 'Notice 5', 'Retention 90 to 365 days on premise'),
     COM=('Silent', 'Notice 3', 'Not addressed'))
code('S-ABBMC', 'OUT',
     PUR=('Silent', 'Notice 3', 'No restriction stated'),
     DER=('Silent', 'Notice 3', 'Not addressed'),
     ONW=('Qualified', 'Notice 2', 'Third-party access under a DRLA signed by user and third party; licensed API'),
     VER=('Silent', 'Notice 4', 'Not addressed'),
     ENF=('Silent', 'Notice 6', 'Not addressed'),
     PTM=('Silent', 'Notice 5', 'Not addressed'),
     COM=('Qualified', 'Notice 2', 'KPI and event knowledge base declared trade secrets'))
# ---- Sandvik
code('S-SAN', 'IN',
     PUR=('Permissive', '16.1.1', 'Broad supplier uses of input and output data'),
     DER=('Permissive', '16.1.1(j)', 'Supplier may train ML or AI systems on input and output data'),
     ONW=('Qualified', '13.1(c); 31.2', 'Commercially reasonable efforts to bind recipients; responsible for subcontractors'),
     VER=('Silent', 'Whole document', 'No purchaser audit right'),
     ENF=('Silent', 'Whole document', 'No purchaser remedy specific to supplier use'),
     PTM=('Silent', 'Whole document', 'Supplier retention of purchaser data not stated'),
     COM=('Silent', 'Whole document', 'Not addressed'))
code('S-SAN', 'OUT',
     PUR=('Restrictive', '17.3', 'Internal business purposes only'),
     DER=('Restrictive', '17.3(b); 17.4', 'No AI training on output or derived data; RM data excluded'),
     ONW=('Restrictive', '17.3', 'Service providers only, equivalent confidentiality, no onward disclosure'),
     VER=('Restrictive', '23.1-23.5', 'Annual audit and activity logging by supplier'),
     ENF=('Restrictive', '17.10(b)', 'Deletion of models, datasets and derivative works on breach'),
     PTM=('Qualified', '26.1(c)', 'Post-termination obligations limited'),
     COM=('Restrictive', '17.9', 'Trade secrets in RM data protected'))
# ---- Kalmar notice
code('S-KALN', 'IN',
     PUR=('Permissive', 'Purposes', 'Own use including new products and AI'),
     DER=('Permissive', 'Purposes', 'Derived data for any lawful purpose including sale if non-identifying'),
     ONW=('Qualified', 'Sharing', 'Third parties only for permitted purposes; processors under own responsibility'),
     VER=('Silent', 'Logs', 'System logs held by Kalmar; no user right'),
     ENF=('Qualified', 'Complaints', 'Statutory complaint only'),
     PTM=('Permissive', 'Storage', 'Up to ten years or longer where authorised'),
     COM=('Silent', 'Whole notice', 'Not addressed'))
code('S-KALN', 'OUT',
     PUR=('Qualified', 'User restrictions', 'Unlawful purposes barred; separate agreement may apply'),
     DER=('Restrictive', 'User restrictions', 'No inference of Kalmar economic situation, assets, production methods'),
     ONW=('Restrictive', 'User restrictions', 'No sharing for competing products; gatekeeper ban; NDA for trade secrets'),
     VER=('Silent', 'Whole notice', 'Not addressed'),
     ENF=('Silent', 'Whole notice', 'Not addressed'),
     PTM=('Silent', 'Whole notice', 'Not addressed'),
     COM=('Restrictive', 'User restrictions', 'Competing products barred'))
# ---- Kalmar Data Annex
code('S-KALA', 'IN',
     PUR=('Qualified', '9(a)-(g); 10', 'Enumerated purposes including AI development; sharing in pursuit of purposes'),
     DER=('Permissive', '9(f); 9(g)', 'Derived data; provision to third parties for commercial or research purposes if non-identifying'),
     ONW=('Qualified', '10; 8', 'Third parties and group companies for purposes; annex passed to end customer'),
     VER=('Silent', 'Whole annex', 'No customer audit, logs or records right'),
     ENF=('Silent', '25; 30', 'Only general termination events and termination on modification'),
     PTM=('Permissive', '27(a)', 'Kalmar keeps right to use and share pre-termination data'),
     COM=('Restrictive', '10', 'Kalmar must not use data in a manner that could undermine the commercial position of the user'))
code('S-KALA', 'OUT',
     PUR=('Qualified', '15', 'List of prohibited purposes'),
     DER=('Restrictive', '15(b); 15(c); 22', 'No economic insights, no reverse engineering; no IP licence'),
     ONW=('Restrictive', '15(a); 15(e); 16; 18; 20', 'No competitors, gatekeepers or non-EU recipients; NDA where trade secrets'),
     VER=('Qualified', '13', 'Customer documentation on duly substantiated request'),
     ENF=('Qualified', '16; 20', 'Refusal of sharing where undertakings refused'),
     PTM=('Silent', '27', 'Customer obligations after termination not addressed'),
     COM=('Restrictive', '15(a); 20(c)', 'Competitor recipients excluded'))
# ---- Caterpillar
code('S-CAT', 'IN', **{d: OS for d in DIMS})
code('S-CAT', 'OUT',
     PUR=('Qualified', 'Guidelines', 'Use within approved offerings'),
     DER=('Restrictive', 'Guidelines', 'No aggregation outside the dealer data set'),
     ONW=('Restrictive', 'Guidelines', 'Formal agreements; no hosting of sensitive data'),
     VER=('Restrictive', 'Guidelines', 'Dealer records to Caterpillar within 30 days'),
     ENF=('Restrictive', 'Guidelines', 'Revocation of preferred status'),
     PTM=('Silent', 'Guidelines', 'Not addressed'),
     COM=('Silent', 'Guidelines', 'Not addressed'))
# ---- Bauer
code('S-BAU', 'IN',
     PUR=('Qualified', 'Related services c', 'Own legitimate purposes such as development'),
     DER=('Silent', 'Whole notice', 'Not addressed'),
     ONW=('Restrictive', 'Related services c', 'Third-party use only as agreed with the user; cloud providers bound to confidentiality'),
     VER=('Silent', 'Whole notice', 'Not addressed'),
     ENF=('Qualified', 'Related services g', 'Statutory complaint'),
     PTM=('Qualified', 'Related services d', 'Deletion when purpose fulfilled where permissible'),
     COM=('Silent', 'Whole notice', 'Not addressed'))
code('S-BAU', 'OUT',
     PUR=('Silent', '', 'Not addressed'), DER=('Silent', '', 'Not addressed'), ONW=('Silent', '', 'Not addressed'),
     VER=('Silent', '', 'Not addressed'), ENF=('Silent', '', 'Not addressed'), PTM=('Silent', '', 'Not addressed'),
     COM=('Qualified', 'h', 'Trade-secret notice only'))
# ---- Dürr
code('S-DUR', 'IN', **{d: NF for d in DIMS})
code('S-DUR', 'OUT',
     PUR=('Silent', '', 'Not addressed'), DER=('Silent', '', 'Not addressed'),
     ONW=('Qualified', '5a-5d', 'Read-only interface; third-party access project-specific'),
     VER=('Silent', '', 'Not addressed'), ENF=('Silent', '', 'Not addressed'), PTM=('Silent', '', 'Not addressed'), COM=('Silent', '', 'Not addressed'))
# ---- idealworks
code('S-IDW', 'IN',
     PUR=('Silent', '', 'Not addressed'), DER=('Silent', '', 'Not addressed'), ONW=('Silent', '', 'Not addressed'),
     VER=('Silent', '', 'Not addressed'), ENF=('Silent', '', 'Not addressed'),
     PTM=('Qualified', '3.1; 4', 'Non-personal data deleted at regular intervals'), COM=('Silent', '', 'Not addressed'))
code('S-IDW', 'OUT',
     PUR=('Silent', '', 'Not addressed'), DER=('Silent', '', 'Not addressed'),
     ONW=('Qualified', '7', 'Data access agreement required with third party'),
     VER=('Silent', '', 'Not addressed'), ENF=('Silent', '', 'Not addressed'), PTM=('Silent', '', 'Not addressed'), COM=('Silent', '', 'Not addressed'))
# ---- Catena-X Data Exchange Governance (role-based: binds whichever party consumes)
code('S-CXDEG24', 'ROLE',
     PUR=('Restrictive', '2.2', 'Data consumer may only use data in line with agreed purposes'),
     DER=('Silent', 'Whole document', 'Not addressed'),
     ONW=('Restrictive', '2.1; 2.2', 'One-up/one-down; affiliates only with consumer ensuring compliance'),
     VER=('Silent', 'Whole document', 'No audit, logging or monitoring'),
     ENF=('Silent', 'Whole document', 'No enforcement or dispute mechanism'),
     PTM=('Silent', '2.4', 'Return or deletion heading left as placeholder'),
     COM=('Silent', 'Whole document', 'Not addressed'))
code('S-CXDEG25', 'ROLE',
     PUR=('Restrictive', '2.2', 'Data consumer may only use data in line with agreed purposes'),
     DER=('Silent', 'Whole document', 'Not addressed'),
     ONW=('Restrictive', '2.1; 2.2', 'One-up/one-down; affiliates only with consumer ensuring compliance'),
     VER=('Silent', '1', 'Certified connector and registration; no audit, logging or monitoring'),
     ENF=('Qualified', '2.6', 'German law; venue at the data provider\'s registered office'),
     PTM=('Silent', '2.4', 'Return or deletion heading left as placeholder'),
     COM=('Silent', 'Whole document', 'Not addressed'))

# subcategories by (doc, direction): verification type, enforcement types, commercial-position types,
# technical enforcement capacity stated for the protected party, implementation evidence, compliance evidence
SUB = {
 ('S-KOM', 'IN'): ('None', 'None', 'Economic-insight bar on host', 'Not stated'),
 ('S-KOM', 'OUT'): ('Audit right', 'Deletion of host data; technical prevention (TPMs)', 'Competition bar; economic-insight bar', 'Technical protection measures (6.3)'),
 ('S-VTR', 'OUT'): ('Documents on request', 'Termination; arbitration; technical prevention (TPMs)', 'Competition bar; economic-insight bar', 'Technical protection measures (Annex 1 1.8(iii))'),
 ('S-ABBL', 'IN'): ('None', 'Dispute route; statutory complaint', 'Monetisation and AI rights to host', 'Not stated'),
 ('S-ABBDP', 'IN'): ('Logs held by host only', 'Statutory complaint', 'None', 'Not stated'),
 ('S-ABBMC', 'OUT'): ('None', 'None', 'Trade-secret designation', 'Licensed API access (DRLA)'),
 ('S-SAN', 'IN'): ('None', 'None', 'AI training rights to host', 'Not stated'),
 ('S-SAN', 'OUT'): ('Audit right; activity logging', 'Deletion of derivatives; certification', 'Trade-secret protection', 'Activity logging (23)'),
 ('S-KALN', 'IN'): ('Logs held by host only', 'Statutory complaint', 'Derived-data sale to host', 'Not stated'),
 ('S-KALN', 'OUT'): ('None', 'None', 'Competition bar; economic-insight bar; NDA', 'Technical protections referred to'),
 ('S-KALA', 'IN'): ('None', 'None', 'Commercial-position protection for user; derived-data sale to host', 'Not stated'),
 ('S-KALA', 'OUT'): ('Documents on request', 'Refusal of sharing', 'Competition bar; economic-insight bar; no IP licence', 'Not stated'),
 ('S-CAT', 'OUT'): ('Records on request (30 days)', 'Revocation', 'None', 'Not stated'),
 ('S-BAU', 'IN'): ('None', 'Statutory complaint', 'None', 'Not stated'),
 ('S-CXDEG25', 'ROLE'): ('None', 'Governing law and venue', 'None', 'Registered connector required'),
}

# ---- second expansion and consistency corrections (10 December 2026, afternoon)
from master_expansion import CODES2, SUB2, CORRECTIONS  # noqa: E402
for _k, _v in CODES2.items():
    C[_k] = {d: tuple(x) for d, x in _v.items()}
SUB.update(SUB2)
for (_doc, _d, _dim), _new, _why in CORRECTIONS:
    C[(_doc, _d)][_dim] = tuple(_new)

# ---- final targeted corrections (E5)
from master_corrections import JUSTIFICATION_FIXES, SUB_FIXES  # noqa: E402
for (_doc, _d, _dim), _v in JUSTIFICATION_FIXES.items():
    assert C[(_doc, _d)][_dim][0] == _v[0]
    C[(_doc, _d)][_dim] = tuple(_v)
SUB.update(SUB_FIXES)

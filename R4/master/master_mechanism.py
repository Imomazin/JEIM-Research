"""Mechanism-discrimination matrix and the decomposition of verification and enforcement (P2).
Evidence status per variable: D directly evidenced in a cited source; I inferred; U unknown."""

MECH_HEADER = ['Case', 'Required variation', 'Arrangement', 'Relative power', 'Holder of the copy', 'Drafting authority',
               'Source can observe use', 'Written verification right for source', 'Observed outcome', 'What the case discriminates', 'Sources']
MECH = [
    ['Base', 'Manufacturer hosts, drafts and observes', 'Komatsu, Sandvik, Kalmar, MAN, BHS, MPP and 5 others',
     'Manufacturer larger than most customers (I)', 'Manufacturer (D)', 'Manufacturer (D)', 'No (D: no right or access stated)',
     'None in 11 of 11 inbound-governing arrangements (D)', 'Verification held only by the data holder', 'Nothing: all variables coincide', 'Coding sheet'],
    ['A', 'Powerful party that does not hold the copy', 'BMW as provider of fleet quality data and demand data in Catena-X',
     'BMW larger than most suppliers (I)', 'Supplier receiving the data (D: architecture)', 'Association rulebook (D)',
     'No (D: usage policies not technically enforceable; no audit right)', 'None (D)', 'Powerful provider without verification',
     'Power without the copy does not yield verification: against resource dependence as sufficient explanation', 'S-CX0123; S-CXDEG25; S-CXONB; S-CXQM'],
    ['B', 'Customer holds the data but does not draft', 'Dürr SOMAC (local storage); Kalmar annex where customer is data holder',
     'Not assessed (U)', 'Customer (D)', 'Manufacturer (D)', 'Not applicable: no flow to manufacturer (Dürr) (D); not stated (Kalmar) (U)',
     'Not applicable or none (D)', 'No inbound asymmetry where no data reach the manufacturer', 'Drafting without holding does not produce the inbound gap', 'S-DUR; S-KALA'],
    ['C', 'Manufacturer holds data under terms it did not draft', 'Commission model contractual terms (draft Annex II)',
     'Not specified (U)', 'Data holder (D)', 'Neutral drafter: Commission and expert group (D)', 'No (D: no user information or audit right on holder use)',
     'None for user; documentation and optional security audit for holder (D)', 'Verification asymmetry persists without host drafting',
     'Drafting authority not necessary for the verification asymmetry', 'S-MCT'],
    ['D', 'Neutral operator without drafting authority', 'SCSN foundation and service providers; IOXIO broker in the Sitra pilot',
     'Not assessed (U)', 'Participants; broker does not store data (D for Sitra statement)', 'Foundation chairs agreements (D SCSN); not stated (Sitra)',
     'Not stated (U)', 'Not stated (U)', 'Indeterminate', 'Cannot discriminate: governance terms not published', 'S-SCSN; S-SITRA'],
    ['E', 'Participant holds a copy but cannot set usage rights alone', 'Catena-X consumer under provider policy and governance',
     'Varies by exchange (I)', 'Consumer (D)', 'Association rulebook plus provider policy (D)', 'Provider cannot observe use (D: legal enforcement only)',
     'None for provider (D)', 'The party that cannot set usage rights still controls observation',
     'Observation follows the copy, not the right to set terms', 'S-CXDEG25; S-CXONB; S-CX0152'],
    ['F', 'Source holds independently verifiable monitoring rights', 'None found in 62 sources examined',
     'Not applicable', 'Not applicable', 'Not applicable', 'Not applicable', 'Closest: exchange logs and contract snapshots on both sides (EDC); yearly external conformity check of PCF methodology',
     'Not found', 'The disconfirming case for P2 was sought and not found; absence in this set is not absence in practice', 'S-CXONB; S-PCFKIT; S-CXCAF'],
]

# P2 decomposition: for each manufacturer arrangement and direction
P2_HEADER = ['Arrangement', 'Direction', 'Written verification right', 'Access to verification evidence', 'Technical verification capacity',
             'Enforcement credibility (specific remedy)', 'Actual enforcement', 'Observed compliance']
P2 = [
    ['Komatsu', 'Inbound', 'None', 'None stated', 'Not stated', 'None specific', 'No evidence', 'No evidence'],
    ['Komatsu', 'Outbound', 'Audit on reasonable doubt (Art. 8)', 'Audit', 'Technical protection measures (6.3)', 'Erasure after breach (11.4(a))', 'No evidence', 'No evidence'],
    ['Volvo Trucks', 'Outbound', 'Documentation on request (2.6)', 'Documents', 'Technical protection measures', 'Termination; arbitration (6.2; 9.2)', 'No evidence', 'No evidence'],
    ['ABB licence', 'Inbound', 'None', 'None stated', 'Not stated', 'Dispute route; complaint (1.5)', 'No evidence', 'No evidence'],
    ['ABB notices (2)', 'Inbound', 'None', 'Logs held by ABB without user access (DPM notice)', 'Not stated', 'Complaint only', 'No evidence', 'No evidence'],
    ['Sandvik', 'Inbound', 'None', 'None stated', 'Not stated', 'None specific', 'No evidence', 'No evidence'],
    ['Sandvik', 'Outbound', 'Annual audit; activity logging (23)', 'Audit and logs', 'Activity logging', 'Deletion of models and derivatives (17.10(b))', 'No evidence', 'No evidence'],
    ['Kalmar annex', 'Inbound', 'None', 'None stated (notice: logs held by Kalmar)', 'Not stated', 'None specific', 'No evidence', 'No evidence'],
    ['Kalmar annex', 'Outbound', 'Documentation on request (13)', 'Documents', 'Not stated', 'Refusal of sharing (16; 20)', 'No evidence', 'No evidence'],
    ['Caterpillar', 'Outbound', 'Records within 30 days', 'Records', 'Not stated', 'Revocation of status', 'No evidence', 'No evidence'],
    ['BHS', 'Inbound', 'None', 'None stated', 'Technical and organisational measures (1.4)', 'Complaint; dispute body', 'No evidence', 'No evidence'],
    ['MAN', 'Inbound', 'None', 'None stated', 'Not stated', 'None specific', 'No evidence', 'No evidence'],
    ['MAN', 'Outbound', 'None', 'None stated', 'Technical protection measures (4.5)', 'Suspension for trade secrets (6.2(c))', 'No evidence', 'No evidence'],
    ['MPP', 'Inbound', 'None', 'None stated', 'Not stated', 'Complaint; termination on amendment', 'No evidence', 'No evidence'],
    ['MPP', 'Outbound', 'Holder audit; access log (6.3.1; 6.3.4)', 'Audit and logs', 'Not stated', 'Suspension; erasure; compensation (6.4; 6.5)', 'No evidence', 'No evidence'],
    ['BAUER, Dürr, idealworks', 'Both', 'None', 'None stated', 'Read-only interface (Dürr)', 'Complaint (BAUER)', 'No evidence', 'No evidence'],
]

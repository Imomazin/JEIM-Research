"""Final targeted corrections (E1-E12), 10 December 2026, evening. Each record cites the verified source.
Applied on import by master_coding, master_register, master_mechanism and master_other."""

# ---- E5: justification text corrected; codes unchanged (silence remains silence)
JUSTIFICATION_FIXES = {
    ('S-ABBDP', 'IN', 'VER'): ('Silent', 'Notice 4; Annex A', 'User logs about portal usage and data upload logs listed among data ABB stores; notice silent on any user right to inspect logs or records of ABB use'),
    ('S-KALN', 'IN', 'VER'): ('Silent', 'Logs; How to access', 'Event and system logs listed among data; user may access the Data by MyKalmar ticket; no right to records of Kalmar\'s own use stated'),
}
SUB_FIXES = {('S-ABBDP', 'IN'): ('None stated (logs listed among data held; silent on access)', 'Statutory complaint', 'None', 'Not stated')}

# ---- E4a: FR11 R1 primary status aligned with the register method and with FR10, which applies the same
# Data Exchange Governance s. 2.2 (S-CXDEG25 is a listed source of FR11); technical capability kept as a qualifier
FR_FIXES = {
    ('FR11', 'R1'): ('Satisfied in contractual design', 'DEG 2.2 consumer bound to agreed purposes; supplier sets usage purpose in contract definition',
                     'Supplier-defined access (BPN) and usage policies; access enforced at release; usage not technically enforced (2023 guide)'),
}
TECH_QUALIFIER = {('FR11', 'R1'): 'Technical capability supports specification and release (access policy); does not enforce use after receipt'}

# ---- E2b: purpose of the six outbound written verification rights (and the separately coded template)
VERIFICATION_PURPOSE_HEADER = ['Source', 'Arrangement in the 13 outbound', 'Clause', 'Verified content', 'Purpose class', 'Reach to verification of data use', 'Statutory link']
VERIFICATION_PURPOSE = [
    ['S-KOM', 'Yes', 'Art. 8.1-8.2', 'Audit to safeguard confidential information in Komatsu Data and Komatsu\'s rights and interests under the terms; five business days\' notice', 'Mixed: trade-secret confidentiality and contract compliance', 'Indirect: compliance with the terms of use', 'Trade-secret measures (Art. 4(6)); audit itself a contractual choice'],
    ['S-VTR', 'Yes', 'cl. 2.6(i), (iii), (vii)', 'Measures for confidentiality and security; demonstration of entitlement; documentation Volvo may reasonably require to verify compliance', 'Mixed: security, entitlement and contract compliance', 'Indirect: compliance with the agreement', 'Trade-secret measures (Arts 4(6), 5(9)); documentation right contractual'],
    ['S-SAN', 'Yes', 'cl. 23.1-23.5; 33.5', 'Activity logging for security and audit; information to evidence acceptable-use compliance; one audit a year of use of the services and licence', 'Licence compliance and acceptable use', 'Partial: audit covers use of the services and compliance, which can include data use', 'Not statutory (digital-service terms)'],
    ['S-KALA', 'Yes', 's. 13', 'Documentation on duly substantiated request evidencing ownership or contractual entitlement to use the product', 'Entitlement (user status)', 'None', 'Entitlement of the user under Art. 4(1)'],
    ['S-CAT', 'Yes', 'Third Party Guidelines', 'Dealers provide records on third-party hosting, access to or other use of sensitive data within 30 days, to ensure third-party requirements are met', 'Verification of actual data use', 'Direct: records of hosting, access and use', 'Not statutory (ecosystem programme)'],
    ['S-MPP', 'Yes', 's. 6.3.1; 6.3.4', 'Log of representatives with access to trade secrets; security conformity assessment audit verifying trade-secret protection measures', 'Trade-secret protection (security conformity)', 'None beyond access to trade secrets', 'Implements protective measures under Arts 4(6), 5(9); audit is a contractual choice'],
    ['S-MCT', 'No (template, coded separately)', 'Annex II cl. 1.2.1; 5.2.3', 'Supporting documents on user status; optional annual security audit of trade-secret measures', 'Entitlement and trade-secret protection', 'None', 'Optional contractual implementation of Arts 4(6), 5(9)'],
]

# ---- E2a: classification of onward-transfer and flow-down provisions
FLOWDOWN_HEADER = ['Source', 'Direction protected', 'Clause', 'Verified content', 'Classification', 'Statutory link']
FLOWDOWN = [
    ['S-KOM', 'Source (inbound)', 'cl. 4.8; 4.9', 'Third parties use data only for clause 4.5 purposes; processors may be engaged', 'Implements holder duty to bind third parties, one tier', 'Art. 4(14) second sentence'],
    ['S-MAN104', 'Source (inbound)', 'cl. 4.2', 'Third parties bound to purposes and limits', 'Implements holder duty to bind third parties', 'Art. 4(14) second sentence'],
    ['S-MCT', 'Source (inbound)', 'cl. 3.2.1', 'Third parties bound by use limits and protection measures', 'Template implementation of holder duty', 'Art. 4(14)'],
    ['S-SAN', 'Source (inbound)', 'cl. 13.1(c)', 'Commercially reasonable efforts to bind recipients', 'Weaker than the statutory duty', 'Art. 4(14) (not Data Act terms)'],
    ['S-BHS', 'Source (inbound)', 'cl. 5.2; 6.2', 'Sharing with affiliates and contractors; no flow-down stated', 'Silent on the statutory duty', 'Art. 4(14)'],
    ['S-MPP', 'Source (inbound)', 'cl. 4.1.2', 'Sharing with distributors, suppliers and service providers; no flow-down stated', 'Silent on the statutory duty', 'Art. 4(14)'],
    ['S-BAU', 'Source (inbound)', 'Notice c', 'Third-party use only as agreed with the user', 'Restates statutory limit', 'Art. 4(14) first sentence'],
    ['S-ABBL', 'Holder (outbound)', 'cl. 1.4', 'On transfer of the product, customer must include terms granting ABB permission to use the data', 'Succession of user status (carries the holder\'s use licence)', 'None specific'],
    ['S-MAN104', 'Holder (outbound)', 'cl. 5.2', 'Assignment to a subsequent user, subject to its acceptance', 'Succession of user status', 'None specific'],
    ['S-KALA', 'Holder (outbound)', 's. 24', 'On permanent transfer the transferee accepts the annex as a new customer', 'Succession of user status', 'None specific'],
    ['S-KALA', 'Holder (outbound)', 's. 8', 'Kalmar\'s counterparty must include the annex in its agreement with the end customer', 'Different contractual relationship (distribution chain)', 'None specific'],
    ['S-VTR', 'Holder (outbound)', 'cl. 2.9', 'Third parties engaged on the user\'s behalf assume obligations no less stringent; user fully liable', 'Extends beyond statute (user\'s own processors)', 'Related to Arts 5(9), 6(2)(c)'],
    ['S-KALA', 'Holder (outbound)', 's. 15(a), (e); 16; 18; 20', 'No competitors or gatekeepers; NDA for trade secrets; no non-EU recipients', 'Mixed: statutory (gatekeeper, trade secrets) and beyond statute (non-EU recipients)', 'Arts 4(6), 5(9), 6(2)(d)'],
    ['S-MPP', 'Holder (outbound)', 's. 6.3.2-6.3.3; 7.2.1(e)', 'Third-party confidentiality undertakings; user liable; gatekeeper ban', 'Implements statutory trade-secret and gatekeeper duties', 'Arts 5(9), 6(2)(d)'],
    ['S-SAN', 'Holder (outbound)', 'cl. 17.3', 'Internal business purposes; no disclosure to third parties without consent', 'Beyond statute (digital-service terms)', 'Not Data Act terms'],
    ['S-CAT', 'Holder (outbound)', 'Third Party Guidelines', 'Formal agreements with third parties; hosting limits', 'Different relationship (dealer and third-party programme)', 'None specific'],
]

# ---- E3: amendment authority and observed adaptation
AMENDMENT_HEADER = ['Source', 'Clause', 'Verified content', 'Type', 'Exercise observed']
AMENDMENT = [
    ['S-KOM', 'Art. 7.1', 'Komatsu may unilaterally alter the specifications of the data or the access arrangements, or remove data access, if objectively justified, with notice where access may be negatively affected', 'Authority over data specifications and access arrangements', 'Not observed (one version)'],
    ['S-VTR', 'cl. 1.5', 'Volvo may amend the agreement at any time, with or without notice; continued access after publication is acceptance', 'General amendment authority; acceptance by continued use', 'Not observed (one version)'],
    ['S-KALA', 's. 21; s. 30', 'Kalmar may change data specifications or access arrangements if objectively justified; data holder may modify the annex for a valid reason on 30 days\' notice; customer may terminate, otherwise deemed acceptance', 'General amendment authority with termination right', 'Not observed (one version)'],
    ['S-MPP', 's. 9.3', 'Data holder may amend at its reasonable discretion; notice for substantial changes; deemed acceptance without termination', 'General amendment authority with termination right', 'Not observed (one version)'],
    ['S-MAN104; S-MAN102', 'Whole documents', 'No amendment clause in either version; clauses read unchanged between June 2025 and May 2026 renditions', 'None stated', 'No substantive change detected'],
]

# ---- E9c and E3: proposition and case records
CASE_FIXES = {
    'X1': ('X1', 'A-BAU', 'Source-protective terms weaker than host-protective terms', 'Source-protective term stronger on four of seven dimensions', 'Contradiction', 'Notice restates statutory limits on third-party use (Art. 4(14)) and says little about host interests; no duty stated equally for BAUER and users', 'Level D notice', 'Qualifies P1 for notices; consistent with statutory role allocation; does not show a symmetric statutory duty', 'Qualifies'),
}
CHANGE_LOG = [
    ('E5', 'S-ABBDP IN VER', 'Justification corrected; code Silent unchanged', 'ABB (2025a) Annex A; notice silent on log access'),
    ('E5', 'S-KALN IN VER', 'Justification corrected; code Silent unchanged', 'Kalmar (2025a): event logs listed; MyKalmar ticket access to Data'),
    ('E4a', 'FR11 R1', 'Primary status Supported by technical capability -> Satisfied in contractual design; technical capability recorded as qualifier', 'Catena-X (2025a) s. 2.2; FR10 R1 treatment; register method'),
    ('E2b', 'Verification purpose table', 'Added classification of six outbound rights and template', 'Clauses listed in the table'),
    ('E2a', 'Flow-down table', 'Added classification of onward-transfer provisions', 'Regulation (EU) 2023/2854 Art. 4(14), 5(9), 6(2); clauses listed'),
    ('E3', 'Amendment table; P4b', 'Added amendment-authority records; P4b reclassified', 'Komatsu Art. 7.1; Volvo cl. 1.5; Kalmar s. 21, 30; Tedd s. 9.3'),
    ('E9c', 'Case X1; B2', 'BAUER no longer cited for symmetric statute; B2 not assessed', 'BAUER notice sections c, d, g, h'),
]

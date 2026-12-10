"""Tables C, E, F, G, H and Flow Register applications for the master database."""

# ------------------------------------------------------------------ Table C: directional flows
# id, arrangement, from, to, direction, data, original/derived, purpose, mechanism, contractual basis, technical basis, onward status, status class, locator
FLOWS = [
 ('F-KOM-1', 'A-KOM', 'Customer equipment', 'Komatsu', 'IN', 'Telematics data', 'Original', 'Services, development, AI', 'Telematics unit to Komatsu systems', 'Telematics terms 4.5', 'Not stated', 'To affiliates, dealers, third parties (4.8)', 'Contractually authorised', 'S-KOM 4.5'),
 ('F-KOM-2', 'A-KOM', 'Komatsu', 'Third parties; processors', 'IN-onward', 'Telematics data', 'Original', 'Komatsu purposes', 'Not stated', '4.8; 4.9', 'Not stated', 'Processors may engage further processors', 'Contractually authorised', 'S-KOM 4.8-4.9'),
 ('F-KOM-3', 'A-KOM', 'Komatsu', 'Purchasers of derived data', 'IN-derived', 'Aggregated, inferred or derived data', 'Derived', 'Any lawful purpose', 'Not stated', '4.5(f)', 'Not stated', 'Sale permitted if non-identifying', 'Contractually authorised', 'S-KOM 4.5(f)'),
 ('F-KOM-4', 'A-KOM', 'Komatsu', 'Customer; customer-designated third party', 'OUT', 'Telematics and Komatsu data', 'Original', 'Customer use', 'Komatsu provision', '4.1-4.4', 'Technical protection measures (6.3)', 'Customer must inform Komatsu', 'Contractually authorised', 'S-KOM 4.1-4.4'),
 ('F-VTR-1', 'A-VTR', 'Volvo Trucks', 'User; third party', 'OUT', 'Product and related service data', 'Original', 'Agreed purposes', 'Volvo provision', '2.4', 'Technical protection measures', 'Further handlers bound (2.9)', 'Contractually authorised', 'S-VTR 2.4-2.9'),
 ('F-ABBL-1', 'A-ABBL', 'Customer', 'ABB and sublicensees', 'IN', 'Machine data', 'Original and derived', 'Development including AI', 'Not stated', '1.1', 'Not stated', 'Multi-tier sublicensing', 'Contractually authorised', 'S-ABBL 1.1'),
 ('F-ABBDP-1', 'A-ABBDP', 'Customer sensors', 'ABB cloud', 'IN', 'Related service data', 'Original', 'Analytics; R&D including AI', 'Gateway to cloud', 'Notice', 'Cloud storage', 'ABB subsidiaries', 'Statutory notice of use', 'S-ABBDP 1-2'),
 ('F-ABBMC-1', 'A-ABBMC', 'Customer control system', 'ABB; ServIS, Snowflake, Salesforce', 'IN', 'Related service data', 'Original', 'Lifecycle services', 'Licensed APIs', 'Notice', 'APIs', 'Named platforms', 'Statutory notice of use', 'S-ABBMC 1-2'),
 ('F-ABBMC-2', 'A-ABBMC', 'ABB', 'User-designated third party', 'OUT', 'Related service data', 'Original', 'Third-party service', 'Licensed API (DaaS)', 'DRLA', 'Licensed API', 'Not stated', 'Statutory notice of use', 'S-ABBMC 2'),
 ('F-SAN-1', 'A-SAN', 'Purchaser equipment', 'Sandvik', 'IN', 'Input, output and RM data', 'Original and derived', 'Services, AI training', 'Not stated', '16.1', 'Not stated', 'Affiliates, distributors, subcontractors', 'Contractually authorised', 'S-SAN 16'),
 ('F-SAN-2', 'A-SAN', 'Sandvik', 'Purchaser; service providers', 'OUT', 'Output data', 'Original', 'Internal business purposes', 'Portal', '17.3', 'Activity logging (23)', 'No onward disclosure', 'Contractually authorised', 'S-SAN 17'),
 ('F-KAL-1', 'A-KAL', 'Customer equipment', 'Data holder (Kalmar, customer or third party)', 'IN', 'Product data', 'Original', 'Agreement, development, AI', 'Servers controlled by Kalmar, the customer or a third party', 'Annex 2, 9', 'Not stated', 'Third parties and group companies (10)', 'Contractually authorised', 'S-KALA 2, 9, 10'),
 ('F-KAL-2', 'A-KAL', 'Kalmar', 'Third parties', 'IN-derived', 'Derived data', 'Derived', 'Commercial or research', 'Not stated', '9(g)', 'Not stated', 'If non-identifying', 'Contractually authorised', 'S-KALA 9(g)'),
 ('F-KAL-3', 'A-KAL', 'Kalmar', 'Data recipient designated by customer', 'OUT', 'Raw data and metadata', 'Original', 'Recipient purposes', 'MyKalmar ticket', '17-20', 'Not stated', 'EU recipients only (18)', 'Contractually authorised', 'S-KALA 17-20'),
 ('F-CAT-1', 'A-CAT', 'Caterpillar and dealers', 'Third parties', 'OUT', 'Cat digital data', 'Original', 'Approved offerings', 'Not stated', 'Guidelines', 'Not stated', 'No aggregation outside dealer data set', 'Contractually required', 'S-CAT'),
 ('F-BAU-1', 'A-BAU', 'Customer equipment', 'BAUER', 'IN', 'Related service data', 'Original', 'Development', 'Not stated', 'Notice c', 'Cloud providers', 'Third parties only as agreed with user', 'Statutory notice of use', 'S-BAU c'),
 ('F-DUR-1', 'A-DUR', 'SOMAC product', 'Customer systems', 'OUT', 'Product data', 'Original', 'Customer use', 'Read-only interface', 'Notice 5', 'Read-only interface', 'Project-specific', 'Statutory notice of use', 'S-DUR 5'),
 ('F-IDW-1', 'A-IDW', 'Robot', 'idealworks', 'IN', 'Product data', 'Original', 'Not stated', 'Not stated', 'Notice', 'Not stated', 'Not stated', 'Statutory notice of use', 'S-IDW 3'),
 ('F-WJD-1', 'A-WJD', 'Customer machines', 'Customer organisation and partners', 'IN-platform', 'Telematics data', 'Original', 'Fleet management', 'Mobile network to cloud', 'Not stated', 'Customer administrator', 'Partners added by customer administrator', 'Described configuration', 'S-WJD'),
 ('F-DCM-1', 'A-CXDCM', 'Customer', 'Supplier', 'ECO', 'Material demand', 'Original', 'cx.dcm.base:1', 'Push to registered endpoint', 'Data Exchange Governance', 'EDC connector; mandatory usage policy', 'Within business relationship', 'Technically specified', 'S-DCM'),
 ('F-DCM-2', 'A-CXDCM', 'Supplier', 'Customer', 'ECO', 'Capacity group', 'Original', 'cx.dcm.base:1', 'Push to registered endpoint', 'Data Exchange Governance', 'EDC connector; mandatory usage policy', 'Within business relationship', 'Technically specified', 'S-DCM'),
 ('F-CXQM-1', 'A-CXQM', 'BMW', 'Suppliers', 'ECO', 'Fleet quality data', 'Original', 'Quality analysis', 'Connectors (e.g. T-Systems)', 'Not stated', 'Certified solutions', 'Not stated', 'Reported operational', 'S-CXQM'),
 ('F-CXKOL-1', 'A-CXKOL', 'Not stated', 'Not stated', 'ECO', 'Traceability data', 'Original', 'Traceability', 'Certified application', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-CXKOL'),
 ('F-CXPCF-1', 'A-CXPCF', 'Not stated (Landshut and Covestro)', 'Not stated', 'ECO', 'Carbon footprint data', 'Derived', 'PCF calculation', 'Siemens certified application', 'Catena-X rulebook', 'Not stated', 'Not stated', 'Pilot or test', 'S-BMWPCF'),
 ('F-FLEX-1', 'A-CXFLEX', 'Flex sites', 'Vehicle assembly plants', 'ECO', 'Authentication data', 'Original', 'Part authentication', 'Peer-to-peer data space', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-FLEX'),
 ('F-HNK-1', 'A-CXHNK', 'Supplier', 'Henkel', 'ECO', 'Battery pass data', 'Original', 'Battery passport', 'EDC and digital twin registry', 'Contract definition', 'Supplier-set access and usage policies', 'Not stated', 'Technically specified', 'S-HNK'),
 ('F-HNK-2', 'A-CXHNK', 'Henkel', 'Supplier', 'ECO', 'Processing feedback notification', 'Derived', 'Confirmation', 'Message broker', 'Not stated', 'Broker required by Henkel', 'Not stated', 'Technically specified', 'S-HNK'),
 ('F-BMWP-1', 'A-CXBMWP', 'Suppliers', 'BMW and network partners', 'ECO', 'Quality and compliance certificates', 'Original', 'Certificate management', 'Catena-X', 'Not stated', 'Not stated', 'Central sharing planned', 'Proposed or planned', 'S-BMWCX'),
 ('F-CN-1', 'A-CNTRUST', 'Not stated', 'Not stated', 'ECO', 'Certificates', 'Original', 'Certificate management', 'Machine-readable policies', 'Not stated', 'Policy-controlled sharing', 'Not stated', 'Pilot or test', 'S-TSYS'),
 ('F-SCSN-1', 'A-SCSN', 'Multiple', 'Multiple', 'ECO', 'Orders, forecasts, drawings, measurement data', 'Original', 'Supply-chain coordination', 'IDS connectors', 'Foundation-chaired agreements', 'Broker, CA, DAPS', 'Not stated', 'Reported operational', 'S-SCSN'),
]

# ------------------------------------------------------------------ Table E: technical enforcement (IDS connector v6 and v5)
# pattern, version, policy class, provider check, consumer check, timing, failure behaviour, logging, notification, downstream applicability, source, implementation evidence, limitation
TECH = [
 ('PROVIDE_ACCESS', 'v6', 'Allow the usage of the data', 'Yes', 'Yes', 'Before provision and on use', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Capability, not deployment'),
 ('PROHIBIT_ACCESS', 'v6', 'Prohibit access', 'Yes', 'No', 'Before provision', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Provider side only'),
 ('USAGE_DURING_INTERVAL', 'v6', 'Interval-restricted usage', 'Yes', 'Yes', 'Before provision and on use', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Capability, not deployment'),
 ('USAGE_UNTIL_DELETION', 'v6', 'Use data and delete it after', 'Yes', 'Yes', 'Scheduled deletion at consumer', 'Not stated', 'No', 'No', 'Data held by consumer connector', 'S-IDS6', 'Documentation only', 'Copies outside the connector not addressed'),
 ('DURATION_USAGE', 'v6', 'Duration-restricted usage', 'No', 'Yes', 'On use', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Consumer side only'),
 ('USAGE_LOGGING', 'v6', 'Local logging', 'No', 'Yes', 'On use', 'Access still granted if clearing house unspecified or message undelivered', 'Yes', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Fails open'),
 ('N_TIMES_USAGE', 'v6', 'Restricted number of usages', 'No', 'Yes', 'On use', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Consumer side only'),
 ('USAGE_NOTIFICATION', 'v6', 'Remote notifications', 'No', 'Yes', 'On use', 'Access still granted if message cannot be sent', 'No', 'Yes', 'Not stated', 'S-IDS6', 'Documentation only', 'Fails open'),
 ('CONNECTOR_RESTRICTED_USAGE', 'v6', 'Connector-restricted usage', 'Yes', 'No', 'Before provision', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Provider side only'),
 ('SECURITY_PROFILE_RESTRICTED_USAGE', 'v6', 'Security level restricted', 'Yes', 'No', 'Before provision (DAT claims)', 'Not stated', 'No', 'No', 'Not stated', 'S-IDS6', 'Documentation only', 'Provider side only'),
]
# policy-class support (21 classes), v5 and v6, as read on 10 Dec 2026
POLICY_CLASSES = [
 (1, 'Allow the usage of the data', 1, 1), (2, 'Connector-restricted data usage', 1, 1), (3, 'Application-restricted data usage', 0, 0),
 (4, 'Interval-restricted data usage', 1, 1), (5, 'Duration-restricted data usage', 1, 1), (6, 'Location restricted policy', 0, 0),
 (7, 'Perpetual data sale (payment once)', 0, 0), (8, 'Data rental (payment frequently)', 0, 0), (9, 'Role-restricted data usage', 0, 0),
 (10, 'Purpose-restricted data usage policy', 0, 0), (11, 'Event-restricted usage policy', 0, 0), (12, 'Restricted number of usages', 1, 1),
 (13, 'Security level restricted policy', 0, 1), (14, 'Use data and delete it after', 1, 1), (15, 'Modify data (in transit)', 0, 0),
 (16, 'Modify data (in rest)', 0, 0), (17, 'Local logging', 1, 1), (18, 'Remote notifications', 1, 1),
 (19, 'Attach policy when distribute to a third party', 0, 0), (20, 'Distribute only if encrypted', 0, 0), (21, 'State restricted policy', 0, 0),
]

# ------------------------------------------------------------------ Table F: contradictory and boundary cases
CASES = [
 ('X1', 'A-BAU', 'Source-protective terms weaker than host-protective terms', 'Source-protective term stronger on four of seven dimensions', 'Contradiction', 'Terms mirror statutory third-party conditions (Data Act Art. 4(14), 6); notice says little about host interests', 'Level D notice', 'Qualifies P1; consistent with statutory boundary condition', 'Qualifies'),
 ('X2', 'A-DUR', 'Asymmetry where data reach the host', 'No data reach the manufacturer; no asymmetry', 'Boundary', 'Product design keeps data local', 'Level D notice', 'Supports the no-flow boundary condition', 'Boundary'),
 ('X3', 'A-KAL', 'No protection of user commercial position against host', 'Annex bars Kalmar from uses that could undermine the user\'s commercial position (s. 10); data holder may be customer or third party', 'Partial contradiction', 'Contract annex drafted after notice; statutory influence (Data Act Art. 4(13)-(14))', 'Level D contract', 'Qualifies P1 on the commercial-position dimension; verification asymmetry persists', 'Qualifies'),
 ('X4', 'A-KOM', 'No protection of customer commercial position', 'Komatsu undertakes not to derive insights about customer economic situation (5.1)', 'Partial contradiction', 'Mirrors Data Act Art. 4(13) duty', 'Level D contract', 'Asymmetry concentrated outside commercial-position dimension', 'Qualifies'),
 ('X5', 'A-CXDCM', 'Host-protective terms stronger', 'Same mandatory policies govern demand and capacity flows in opposite directions', 'Boundary', 'Role-based ecosystem rulebook binds whichever party consumes', 'Level E/F specification', 'Supports shared-rulebook boundary condition; capacity weak in both directions (no audit)', 'Boundary'),
 ('X6', 'A-CXHNK', 'Source lacks enforcement point', 'Supplier as source defines access and usage policies in its own connector', 'Boundary', 'Data-space architecture places the provision check with the provider', 'Level E specification', 'Supports source-controlled enforcement point condition at provision; post-transfer verification still absent', 'Boundary'),
 ('X7', 'A-CXQM', 'Data travel from weaker to stronger party', 'BMW (OEM) sends fleet data to suppliers; each partner reported to retain control', 'Direction reversal', 'OEM is the source in this application', 'Level B report', 'Direction relative to hosting, not relative size, is the relevant variable; terms not published so asymmetry cannot be assessed', 'Indeterminate'),
 ('X8', 'A-SCSN', 'Decentralisation removes asymmetry', 'No central data controller; foundation chairs agreements; verification and enforcement not described', 'Indeterminate', 'Association description lacks terms', 'Level B report', 'Cannot assess; decentralisation alone does not show symmetric capacity', 'Indeterminate'),
 ('X9', 'IDS v6', 'Usage control lets the provider verify consumer use', 'Logging and notification fail open; several patterns checked only at the consumer', 'Qualification', 'Consumer-side enforcement depends on the consumer\'s connector', 'Level E documentation', 'Technical capacity to verify after transfer is limited even where usage control exists', 'Qualifies'),
]

# ------------------------------------------------------------------ Table G: historical comparisons (dated versions only)
HISTORY = [
 ('Catena-X Data Exchange Governance', '1.0 (7 Jun 2024)', '1.0 (30 Sep 2025)', '2024-06-07', '2025-09-30', 'Enforcement and dispute', 'Not stated', 'German law; venue at data provider\'s registered office (2.6)', 'Added', 'Venue favours the provider in each exchange; role-based, not organisation-based', 'S-CXDEG24; S-CXDEG25'),
 ('Catena-X Data Exchange Governance', '1.0 (7 Jun 2024)', '1.0 (30 Sep 2025)', '2024-06-07', '2025-09-30', 'Technical precondition', 'Registered connector', 'Certified (registered) connector (1)', 'Clarified', 'Technical gate on participation, not on use after transfer', 'S-CXDEG24; S-CXDEG25'),
 ('Catena-X Data Exchange Governance', '1.0 (7 Jun 2024)', '1.0 (30 Sep 2025)', '2024-06-07', '2025-09-30', 'Purpose limitation and one-up/one-down', 'Consumer limited to agreed purposes; one-up/one-down', 'Unchanged', 'None', 'Stable role-symmetric purpose rule', 'S-CXDEG24; S-CXDEG25'),
 ('Catena-X Data Exchange Governance', '1.0 (7 Jun 2024)', '1.0 (30 Sep 2025)', '2024-06-07', '2025-09-30', 'Verification and audit', 'Not stated', 'Not stated', 'None', 'No verification capacity in either version', 'S-CXDEG24; S-CXDEG25'),
 ('Catena-X Data Exchange Governance', '1.0 (7 Jun 2024)', '1.0 (30 Sep 2025)', '2024-06-07', '2025-09-30', 'Return or deletion', 'Placeholder heading', 'Placeholder heading', 'None', 'Post-termination left to bilateral agreement in both', 'S-CXDEG24; S-CXDEG25'),
 ('IDS Dataspace Connector usage control', 'v5', 'v6', '', '', 'Supported policy classes', '8 of 21', '9 of 21 (security level added)', 'Added', 'Provider-side gate added; no post-transfer class added', 'S-IDS5; S-IDS6'),
 ('IDS Dataspace Connector usage control', 'v5', 'v6', '', '', 'Enforcement location and failure behaviour', 'Not stated', 'Provider/consumer split stated; logging and notification fail open', 'Documented', 'Documentation change, not necessarily implementation change', 'S-IDS5; S-IDS6'),
]

# ------------------------------------------------------------------ Table H: exclusions and duplications
EXCLUSIONS = [
 ('Duplicate', 'Komatsu manifest 50 and 51', 'Same version v1 (9 Sep 2025); different renditions and checksums', 'Coded once as S-KOM'),
 ('Duplicate', 'BMW PCF release APAC (38) and global (39)', 'Same release', 'Coded once as S-BMWPCF'),
 ('Duplicate', 'Kalmar notice at new.kalmarglobal.com and kalmarglobal.com', 'Same notice', 'Coded once as S-KALN'),
 ('Superseded for arrangement analysis', 'Kalmar notice (S-KALN)', 'Contract annex takes precedence over notice', 'Retained at document level; excluded in arrangement-level sensitivity'),
 ('Excluded', 'John Deere EU data services', 'Body not rendered', 'Not coded'),
 ('Excluded', 'Volvo CE Data Sharing Agreement', 'Not retrievable; Volvo Trucks agreement not treated as equivalent', 'Not coded'),
 ('Excluded', 'Catena-X Operating Model v2.1', 'Not retrievable; author removed dependency', 'Not coded'),
 ('Excluded', 'DCM KIT 25.12', 'Not retrievable; no historical comparison made', 'Not coded'),
 ('Excluded', 'ICIO 2018 and 2026 tables', 'Monetary transactions do not measure data flows; original workbook not accessible for reproduction', 'Removed from analysis'),
 ('Excluded', 'UCI AI4I and NASA C-MAPSS', 'No governance content; simulated data', 'Not used'),
 ('Not independent', 'Catena-X applications (DCM, quality, PCF, Koller, Flex, Henkel, BMW procurement)', 'Same ecosystem rulebook', 'Treated as one independence group'),
 ('Not independent', 'ABB licence and two ABB notices', 'Same corporate group', 'One independence group; separate services'),
 ('Not independent', 'Pilot participant counts (about 50 in China; about 300 in SCSN)', 'Participants are not observations', 'Not counted'),
 ('Preliminary coding corrected', 'batch-03-arrangements W01 direction "supplier to OEM"', 'Source does not state direction', 'Coded "not stated"'),
 ('Preliminary coding corrected', 'batch-03-arrangements W06 and W07 (Wärtsilä; Sandvik-Kalmar battery passport)', 'Not found on cited SCSN page; Sitra page not read', 'Not coded'),
]

# ---- second expansion
from master_expansion import HISTORY2, CASES2, TECH2  # noqa: E402
HISTORY = HISTORY + HISTORY2
CASES = CASES + CASES2
TECH = TECH + TECH2
# precise statement of the v6 failure behaviour, checked against the page on 10 Dec 2026
TECH = [tuple(list(t[:6]) + ['Access still granted if no clearing house is specified or the log message cannot be delivered'] + list(t[7:])) if t[0] == 'USAGE_LOGGING' else
        tuple(list(t[:6]) + ['Access still granted if the notification message cannot be sent'] + list(t[7:])) if t[0] == 'USAGE_NOTIFICATION' else t
        for t in TECH]
from master_expansion import FLOWS2  # noqa: E402
FLOWS = FLOWS + FLOWS2

from master_corrections import CASE_FIXES  # noqa: E402
CASES = [CASE_FIXES.get(c[0], c) for c in CASES]

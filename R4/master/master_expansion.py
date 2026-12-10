"""Second expansion (10 December 2026, afternoon): archived sources read from their original URLs and
new targeted sources. Records follow the same structures as master_data, master_coding and master_other.
Coder: Claude (Anthropic); no second coder."""

# ---------------------------------------------------------------- new sources (Table A structure)
SOURCES2 = [
 ('S-BHS', 'Data-User License Agreement (Corrugator)', 'BHS Corrugated Maschinen- und Anlagenbau', 'Data licence', '2025-08-26', '', 'V1.0', 'EU (German law)', 'https://my.bhs-world.com/download/bhs-data-user-license-agreement', 'new', 'D', 'Included', '', 'Corrugator machine data', 'cl. 1-11; App. 1', ''),
 ('S-MAN104', 'Data EULA (End User License Agreement)', 'MAN Truck & Bus', 'Data licence', '2026-05-15', '2025-09-12', 'EULA/1.0.4/EN (Malta)', 'EU (German law)', 'https://www.man.eu/content/dam/man/corporate/doc/eu-data-act/2026/15052026_EULA_1.0.4_Malta.pdf', 'new', 'D', 'Included', '', 'Vehicle product and related service data', 'cl. 4-7', 'National rendition; later version of S-MAN102'),
 ('S-MAN102', 'Data EULA (End User License Agreement)', 'MAN Truck & Bus', 'Data licence', '2025-06-05', '2025-09-12', 'EULA/1.0.2/GR', 'EU (German law)', 'https://media.man.eu/is/content/MAN/250605_EULA_1.0.2_Greecepdf', 'new', 'D', 'Included (version comparison only)', '', 'As S-MAN104', 'cl. 4-7', 'Different national rendition from S-MAN104'),
 ('S-MPP', 'EU Data Access and Use Agreement (data holder and user)', 'Tedd Engineering (MPP)', 'Data access and use agreement', '2025-09', '', 'September 2025', 'EU', 'https://mpp-global.com/wp-content/uploads/2025/11/MPP-EU-Data-Access-and-Use-Agreement-data-holder-user-15-Oct-2025_.pdf', 'new', 'D', 'Included', '', 'Connected product data', 'cl. 3-9', 'Product type not stated'),
 ('S-MCT', 'Annex to draft Commission Recommendation on non-binding model contractual terms, C(2025) 7750 final, Annex II', 'European Commission', 'Model contractual terms (draft)', '2025-11-19', '', 'C(2025) 7750 final', 'EU', 'https://www.dirittobancario.it/wp-content/uploads/2025/11/Allegato-alla-comunicazione-delal-Commissione-24-novembre-2025-model-contractual-terms-Data-Act.pdf', 'new', 'F', 'Included', '', 'Template for data holder and user', 'Annex II cl. 1-10', 'Draft annex; adopted text Recommendation (EU) 2026/2394 not readable (EUR-Lex refused automated access); read to cl. 10.1'),
 ('S-CX0123', 'CX-0123 Quality Use Case Standard', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '2.1.0 (CX-Io)', 'EU', 'https://catenax-ev.github.io/docs/Io/standards/CX-0123-QualityUseCaseStandard', '7', 'E', 'Included', '', 'OEM and supplier quality data in both directions', 's. 1.3, 2.1.2, 2.1.3', 'Release no longer maintained; read to 100,000 of 121,568 characters'),
 ('S-CX0136', 'CX-0136 Use Case PCF', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '2.2.2 (CX-Titan)', 'EU', 'https://catenax-ev.github.io/docs/Titan/standards/CX-0136-UseCasePCF', '9', 'E', 'Included', '', 'PCF exchange', 's. 1.3, 2.1.2.7.2, 2.2.3, 4.2.2.2', 'Release no longer maintained'),
 ('S-CX0131', 'CX-0131 Circularity Core', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '1.1.1 (CX-Titan)', 'EU', 'https://catenax-ev.github.io/docs/Titan/standards/CX-0131-CircularityCore', '8', 'E', 'Included', '', 'Circularity data', 'Standard', 'Release no longer maintained'),
 ('S-CX0163', 'CX-0163 Special Characteristics', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '1.0.0', 'EU', 'https://catenax-ev.github.io/docs/standards/CX-0163-SpecialCharacteristics', '13', 'E', 'Included', '', 'Supplier measurement data to OEM', 'Standard', ''),
 ('S-CX0135', 'CX-0135 Business Partner Company Certificate Management', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '2.4.0 (CX-Saturn)', 'EU', 'https://catenax-ev.github.io/docs/standards/CX-0135-CompanyCertificateManagement', '26', 'E', 'Included', '', 'Certificates between providers and consumers', 's. 1.3, 2.1.1-2.1.7, 3.2.7-3.2.11', ''),
 ('S-CXGOV', 'Governance framework (regulatory framework)', 'Catena-X Automotive Network e.V.', 'Ecosystem rulebook', '', '', 'CX-Proteus preview', 'EU', 'https://catenax-ev.github.io/docs/next/regulatory-framework/governance-framework', '10', 'F', 'Included', '', 'Rule hierarchy', 'Page', 'Unreleased preview'),
 ('S-CXCAF', 'Catena-X CAB Handbook (CAF), Release Jupiter', 'Catena-X Automotive Network e.V.', 'Certification handbook', '2025-02-03', '', 'Release Jupiter', 'EU', 'https://catena-x.net/wp-content/uploads/2025/04/CatenaX_CAF_Handbook_Eng_Release-Jupiter-1.pdf', '4', 'F', 'Included', '', 'Conformity assessment of providers and solutions', 's. 2, 4, 5, 7-10', ''),
 ('S-CXONB', 'Onboarding Guide for Large Enterprises', 'Catena-X Automotive Network e.V.', 'Ecosystem guidance', '2023-08', '', 'V1.1', 'EU', 'https://catena-x.net/wp-content/uploads/2025/04/OnboardingGuide_LargeEnterprises_V1.1.pdf', '5', 'F', 'Included', '', 'Sovereignty, policies, enforcement', 's. 4.2, 5.2, 5.3, 5.5', 'Read to 100,000 of 131,129 characters; 2023 statement of technical status'),
 ('S-DCMBP', 'DCM KIT business process', 'Eclipse Tractus-X', 'Technical specification', '', '', '26.09', 'Open source', 'https://eclipse-tractusx.github.io/docs-kits/26.09/kits/demand-and-capacity-management-kit/adoption-view/use-case/business-process/', '20', 'E', 'Included', '', 'Demand and capacity roles', 'Page', ''),
 ('S-PCFKIT', 'PCF Exchange KIT adoption view', 'Eclipse Tractus-X', 'Technical specification', '', '', '26.12', 'Open source', 'https://eclipse-tractusx.github.io/docs-kits/kits/product-carbon-footprint-exchange-kit/adoption-view/', '21', 'E', 'Included', '', 'PCF requests and responses', 'Page', 'Read to 100,000 of 155,039 characters'),
 ('S-MATKIT', 'Material Accounting KIT development view', 'Eclipse Tractus-X', 'Technical specification', '', '', 'Next (unreleased)', 'Open source', 'https://eclipse-tractusx.github.io/docs-kits/next/kits/material-accounting-kit/development-view/', '22', 'E', 'Included', '', 'Material data', 'Page', ''),
 ('S-IDSPP', 'Usage Control in the International Data Spaces, position paper', 'International Data Spaces Association', 'Position paper', '2021-03', '', 'Version 3.0', 'Global', 'https://internationaldataspaces.org/wp-content/uploads/dlm_uploads/IDSA-Position-Paper-Usage-Control-in-the-IDS-V3..pdf', '30', 'E', 'Included', '', 'Usage control architecture', 's. 3.2, 3.6.6, 4.2, 4.3, 4.5', 'Read to 100,000 of 173,633 characters'),
 ('S-IDSRBI', 'IDSA Rulebook (index)', 'International Data Spaces Association', 'Ecosystem rulebook', '', '', '2026-4', 'Global', 'https://kb.internationaldataspaces.org/external/rulebook/', '31', 'F', 'Included', '', 'Rulebook structure and maintenance', 'Index', 'Index only; section 105 read separately'),
 ('S-FX', 'Factory-X Demonstrator Booklet', 'Factory-X', 'Project demonstrator booklet', '2026-04', '', 'April 2026', 'Germany', 'https://factory-x.org/wp-content/uploads/Factory-X_Demonstrator-Booklet.pdf', '24', 'C', 'Included', '', '36 demonstrator entries', 'Booklet pp. 5-43', 'Project-authored; most entries demonstrators'),
 ('S-DFA', 'Machine tool usage data for informed decisions', 'Digital Factory Alliance', 'Pilot description', '2025-09-08', '', '', 'EU', 'https://digitalfactoryalliance.eu/use_cases/machine-tool-usage-data-for-informed-decisions/', '15', 'C', 'Included', '', 'Fidia pilot in SM4RTENANCE', 'Page', 'Expected KPIs only'),
 ('S-SITRA', 'Digital Product Passports: catalysing Europe\'s sustainable growth', 'Sitra', 'Working paper', '2024-04-15', '', '', 'Finland', 'https://www.sitra.fi/en/publications/digital-product-passports/', '55', 'C', 'Included', '', 'Four Finnish DPP pilots', 'Pilot sections', 'Wärtsilä not mentioned'),
 ('S-THINKIT', 'BMW data sharing case study', 'Think-it', 'Vendor case study', '', '', '', 'Global', 'https://think-it.io/case-study/BMW-data-sharing', '42', 'B', 'Included', '', 'BMW EDC-based connector', 'Page', 'Vendor-authored; no date'),
 ('S-SIEMENS', 'BMW Catena-X transformation', 'Siemens Advanta', 'Vendor case study', '', '', '', 'Global', 'https://www.siemens-advanta.com/cases/bmw-catena-x-transformation', '54', 'G', 'Included', '', 'BMW supplier onboarding', 'Page', 'Vendor-authored; no date; status not stated'),
 ('S-MODPROD', 'Modular Production onboarding document', 'Fraunhofer IWU; Siemens (Catena-X)', 'Use-case onboarding document', '', '', '', 'EU', 'https://eclipse-tractusx.github.io/assets/files/modular-production-onboarding-3ddc66496450186c71b223cb6b06133f.pdf', '17', 'G', 'Included', '', 'Shop-floor information service', 'Document', 'Survey sample size not stated'),
 ('S-CFXUC', 'Use case explorer', 'Cofinity-X', 'Operator web page', '', '', '', 'EU', 'https://www.cofinity-x.com/use-case-explorer', '46', 'G', 'Included', '', 'Companies named per use case', 'Page', 'Status of use cases not stated'),
 ('S-KITMD', 'KIT master data overview', 'Eclipse Tractus-X', 'Documentation page', '2025-11-07', '', '', 'Open source', 'https://eclipse-tractusx.github.io/documentation/kit-master-data-overview/', '23', 'E', 'Excluded', 'No governance content on data flows', '', '', ''),
 ('S-MDPI', 'Industrial Data Space architecture implementation using FIWARE (Alonso et al., 2018, Sensors 18(7), 2226)', 'Academic authors', 'Academic article', '2018', '', '', '', 'https://www.mdpi.com/1424-8220/18/7/2226', '52', 'E', 'Excluded', 'Academic implementation study; tests access control only, not governance of use', '', '', ''),
 ('S-MX', 'Manufacturing-X programme', 'German Federal Ministry for Economic Affairs and Energy', 'Programme page', '2025-03-31', '', '', 'Germany', 'https://www.bundeswirtschaftsministerium.de/Redaktion/EN/Downloads/M-O/manufacturing-x-program.pdf?__blob=publicationFile', '45', 'G', 'Excluded', 'Only landing page rendered; PDF content not retrieved', '', '', ''),
 ('S-DS40', 'Data Space 4.0 D3.2 maturity assessment', 'Data Space 4.0 CSA', 'Project deliverable', '', '', '', 'EU', 'https://manufacturingdataspace-csa.eu/wp-content/uploads/2025/02/DATA-SPACE-4.0-D3.2-Business-Model-BM-navigator-and-data-space-4.0-maturity-assessment-tool.pdf', '36', '', 'Excluded', 'Unavailable: site returned client error', '', '', ''),
 ('S-DEEREUS', 'Data services (US)', 'John Deere', 'Data statement', '', '', '', 'US', 'https://www.deere.com/en-us/privacy-data/data-services/', '47', 'D', 'Excluded', 'Body not rendered (script only)', '', '', ''),
 ('S-DEEREPU', 'Privacy updates', 'John Deere', 'Privacy page', '', '', '', 'US', 'https://www.deere.com/en-us/privacy-data/privacy-updates', '48', '', 'Excluded', 'Body not rendered (script only)', '', '', ''),
 ('S-WIRPP', 'Privacy policy', 'Wirtgen Group / John Deere', 'Privacy policy', '', '', '', 'US', 'https://www.wirtgen-group.com/en-us/legal/privacy-policy/', '58', '', 'Excluded', 'Read: governs personal data only; out of scope', '', '', ''),
]
# archive items now resolved (manifest id -> status)
ARCHIVE_STATUS = {
 '1': 'Unavailable (404 at source); removed as dependency by author; not retried',
 '18': 'Unavailable: retried 10 Dec 2026, client error',
 '56': 'Unavailable: retried 10 Dec 2026, client error',
 '38': 'Duplicate of 39', '50': 'Duplicate rendition of 51',
 '53': 'Not used: input-output analysis removed',
}

# ---------------------------------------------------------------- new arrangements (Table B structure)
ARRANGEMENTS2 = [
 ('A-BHS', 'BHS Corrugated; users of corrugators', 'Packaging machinery', 'Machine data licence', 'Manufacturer-controlled', 'Customer machines', 'BHS', 'BHS (Weiherhammer data centre or AWS Frankfurt)', 'BHS and user', 'BHS data centre or AWS Frankfurt', 'Manufacturer is data holder', 'None in source', 'S-BHS', 'BHS'),
 ('A-MAN', 'MAN Truck & Bus; customers; affiliates and third parties', 'Trucks and buses', 'Vehicle data licence', 'Manufacturer-controlled', 'Customer vehicles', 'MAN and affiliates', 'MAN', 'MAN and customer', 'Not stated', 'Manufacturer is data holder', 'None in source', 'S-MAN104; S-MAN102', 'MAN'),
 ('A-MPP', 'Tedd Engineering (MPP); users', 'Industrial equipment', 'Data access and use agreement', 'Manufacturer-controlled', 'Customer product', 'Data holder', 'Not stated', 'Data holder and user', 'Not stated', 'Tedd Engineering is data holder', 'None in source', 'S-MPP', 'MPP'),
 ('A-MCT', 'Any data holder and user using the Commission template', 'Cross-sector', 'Model contractual terms', 'Regulatory model template drafted outside the relationship to implement the Data Act', 'User product', 'Data holder', 'Data holder', 'Data holder and user', 'Data holder or processing service', 'Data holder', 'Template only', 'S-MCT', 'COMMISSION'),
 ('A-CXQMS', 'OEMs and suppliers under CX-0123', 'Automotive', 'Quality data in both directions', 'Ecosystem-governed bilateral', 'OEM (fleet, claims); supplier (part analyses)', 'Supplier; OEM', 'Each party', 'Bilateral under Data Exchange Governance', 'Each party', 'Each sender holds its data', 'Specification (E)', 'S-CX0123; S-CXDEG25', 'CATENA-X'),
 ('A-FXBASF', 'BASF; TÜV SÜD; Codewerk; AssetFox; SAP', 'Chemicals', 'Equipment master data and inspection reports', 'Operator-hosted, inspector receives', 'BASF (operator)', 'TÜV SÜD; results returned to BASF', 'Not stated', 'Not stated', 'Not stated', 'Not stated', 'Demonstrator in development (C)', 'S-FX', 'FACTORY-X'),
 ('A-FXPAC', 'Uhlmann; Bayer; TÜV SÜD; SAP or Codewerk', 'Pharmaceutical packaging', 'Machine data provisioning to customer', 'Machine builder provides to customer', 'Uhlmann (machine builder)', 'Bayer (customer) and partners', 'ID-Link', 'Not stated', 'Not stated', 'Not stated', 'Demonstrator (C)', 'S-FX', 'FACTORY-X'),
 ('A-DFA', 'Fidia; machine users; part makers; DGS', 'Machine tools', 'Usage data and prescriptions both ways', 'Pilot data space', 'User (sensor and CNC data); Fidia (prescriptions)', 'Fidia; user', 'DGS Digital Lake', 'Not stated', 'Not stated', 'Not stated', 'Pilot (C); expected KPIs only', 'S-DFA', 'DFA'),
 ('A-SITRA', 'Sandvik; Kalmar; VTT; IOXIO', 'Mining and port machinery', 'Battery product passport', 'Data broker in a data space', 'Value-chain participants', 'Value-chain participants', 'IOXIO data brokerage', 'Not stated', 'Not stated', 'Not stated', 'Pilot (C)', 'S-SITRA', 'SITRA-PILOT'),
 ('A-BMWEDC', 'BMW Group; Think-it', 'Automotive', 'BMW data-space connector', 'Participant-operated connector', 'BMW and partners', 'Partners and BMW', 'BMW cloud', 'Not stated', 'BMW cloud environment', 'Not stated', 'Reported production use (B), vendor-authored', 'S-THINKIT', 'CATENA-X'),
]

# ---------------------------------------------------------------- new codes
OS = ('Outside scope', '', 'Document does not govern this direction')
CODES2 = {
 ('S-BHS', 'IN'): dict(
     PUR=('Qualified', '1.2; 1.3; 5.1', 'Listed purposes include development and training'),
     DER=('Permissive', '5.1', 'Derived data for any lawful purpose; sale of aggregated or derived data; AI solutions'),
     ONW=('Qualified', '5.2; 6.2', 'Affiliates and BHS contractors; third parties by contract or consent; no flow-down stated'),
     VER=('Silent', 'Whole document', 'No user audit, logs or reports on BHS use'),
     ENF=('Qualified', '11.1-11.3', 'Statutory complaint, dispute body and courts only'),
     PTM=('Permissive', '5.1; 10', 'Right of use for an unlimited period'),
     COM=('Qualified', '6.1-6.3', 'Confidentiality for trade secrets and financial data with exceptions')),
 ('S-BHS', 'OUT'): dict(
     PUR=('Silent', 'Whole document', 'No purposes stated for user or recipients'),
     DER=('Silent', 'Whole document', 'No competing-product or insight restriction'),
     ONW=('Silent', 'Whole document', 'No sharing conditions for user or recipients'),
     VER=('Silent', '3; 7', 'BHS access to machines only; no audit of user use'),
     ENF=('Silent', '8.1; 10', 'General liability and termination for good cause only'),
     PTM=('Silent', 'Whole document', 'Not addressed'),
     COM=('Qualified', '6.3', 'Mutual Data Act and trade-secret duties')),
 ('S-MAN104', 'IN'): dict(
     PUR=('Qualified', '4.1', 'Enumerated purposes include research, marketing and algorithm training'),
     DER=('Permissive', '4.1; 4.3', 'Derived data to third parties if non-identifying; sub-licensable commercial grant'),
     ONW=('Qualified', '4.2; 4.3', 'Recipients bound to purposes and limits; sub-licensable through levels without further flow-down'),
     VER=('Silent', 'Whole document', 'No customer audit, records or reports'),
     ENF=('Silent', '6.2(b); 7.1', 'General termination for material breach and courts only'),
     PTM=('Permissive', '6.4(b)', 'MAN keeps using and sharing pre-termination data'),
     COM=('Restrictive', '4.1; 4.2', 'No insight into customer economic situation; recipients bound to the same')),
 ('S-MAN104', 'OUT'): dict(
     PUR=('Silent', 'Whole document', 'Customer own use not addressed'),
     DER=('Silent', 'Whole document', 'No competing-product or insight restriction on customer'),
     ONW=('Restrictive', '5.2', 'Subsequent users must sign agreements with MAN; customer indemnifies'),
     VER=('Silent', 'Whole document', 'No MAN audit or documentation right'),
     ENF=('Qualified', '4.5; 6.2(c)', 'Technical protection measures; suspension or termination for trade secrets'),
     PTM=('Silent', 'Whole document', 'Not addressed'),
     COM=('Qualified', '6.2(c)', 'Trade secrets protected only through suspension right')),
 ('S-MPP', 'IN'): dict(
     PUR=('Qualified', '4.1.1', 'Listed purposes including product improvement'),
     DER=('Permissive', '4.1.1(e)-(g)', 'AI training, derived data, sale of aggregated data'),
     ONW=('Qualified', '4.1.2', 'Sharing with distributors, suppliers and service providers; no flow-down stated'),
     VER=('Silent', 'Whole document', 'No user verification right'),
     ENF=('Qualified', '9.3; 9.7', 'Incident cooperation, termination on material amendment and complaint'),
     PTM=('Permissive', '9.4.3(c)', 'Holder keeps using pre-termination data'),
     COM=('Qualified', '4.1.1(g)', 'Only non-identification of specific data; no economic-insight bar')),
 ('S-MPP', 'OUT'): dict(
     PUR=('Permissive', '7.1', 'Any lawful purpose'),
     DER=('Restrictive', '7.2.1(a)-(d)', 'No competing products, economic insights or reverse engineering'),
     ONW=('Restrictive', '6.3.2; 6.3.3; 7.1; 7.2.1(e)', 'Written agreement to limits; user liable; gatekeeper ban'),
     VER=('Restrictive', '6.3.1; 6.3.4', 'Access log for representatives; holder audit at holder expense'),
     ENF=('Restrictive', '6.4; 6.5.1', 'Suspension, erasure, destruction and compensation'),
     PTM=('Qualified', '6.2.3; 9.4.4', 'Trade-secret duties survive'),
     COM=('Restrictive', '6.2.1; 6.3.1', 'Trade-secret protection measures')),
 ('S-MCT', 'IN'): dict(
     PUR=('Qualified', '3.1.1', 'Listed purposes including new products'),
     DER=('Permissive', '3.1.1(f)', 'Derived data for any lawful purpose if non-identifying'),
     ONW=('Restrictive', '3.2.1', 'Third parties bound by use limits, commercial-position terms and protection measures'),
     VER=('Silent', 'Annex II to cl. 10.1', 'No user audit or information right on holder use'),
     ENF=('Qualified', '4.3; 12 (not read); Art. 37', 'Fundamental non-performance route and complaint'),
     PTM=('Indeterminate', '11.3 (not read)', 'Termination clauses beyond cl. 10 not read'),
     COM=('Restrictive', '3.1.2(a)', 'No insights into user economic situation or undermining of market position')),
 ('S-MCT', 'OUT'): dict(
     PUR=('Permissive', '6.1.1', 'Any lawful purpose'),
     DER=('Restrictive', '6.2.1(a)-(b)', 'No competing product; no insights into holder'),
     ONW=('Qualified', '5.2.2; 6.2.1(d)', 'Notice before sharing trade-secret data; gatekeeper ban'),
     VER=('Qualified', '1.2.1; 5.2.3 (option)', 'Documentation on request; optional annual security audit'),
     ENF=('Restrictive', '5.4.3; 5.5', 'Suspension, erasure, destruction and compensation'),
     PTM=('Qualified', '5.1.4', 'Trade-secret duties survive'),
     COM=('Restrictive', '5.2; 5.3', 'Trade-secret protection measures')),
}
SUB2 = {
 ('S-BHS', 'IN'): ('None', 'Statutory complaint; dispute route', 'Monetisation and AI rights to host', 'Technical and organisational measures (1.4)'),
 ('S-MAN104', 'IN'): ('None', 'None', 'Economic-insight bar on host; monetisation rights to host', 'Not stated'),
 ('S-MAN104', 'OUT'): ('None', 'Technical prevention; suspension', 'Trade-secret designation', 'Technical protection measures (4.5)'),
 ('S-MPP', 'OUT'): ('Audit right; access log', 'Suspension; erasure; compensation', 'Competition bar; economic-insight bar', 'Not stated'),
 ('S-MCT', 'OUT'): ('Documents on request; optional security audit', 'Suspension; erasure; compensation', 'Competition bar; economic-insight bar', 'Not stated'),
}
# consistency correction from the internal review
CORRECTIONS = [
 (('S-CAT', 'OUT', 'VER'), ('Qualified', 'Guidelines', 'Dealer records to Caterpillar within 30 days: records on request, not audit or logging'),
  'Records on request were coded restrictive while documentation on request elsewhere was coded qualified'),
]

# ---------------------------------------------------------------- new history, cases and technical rows
HISTORY2 = [
 ('MAN Data EULA', '1.0.2 (Greece rendition)', '1.0.4 (Malta rendition)', '2025-06-05', '2026-05-15', 'Host use, flow-down, post-termination, technical protection, trade-secret suspension', 'cl. 4.1-4.5, 5.2, 6.2(c), 6.4 as extracted', 'Same clause structure and content at extraction level', 'No change detected', 'Successive versions issued without an amendment clause in either; national renditions differ, so a clause-by-clause comparison of one rendition is still needed', 'S-MAN102; S-MAN104'),
 ('IDS Dataspace Connector usage control', 'v5', 'v6', '', '', 'Logging and notification behaviour', 'Implementation notes: usage allowed "if logged to the Clearing House" and "with notification message"', 'Access still granted if no clearing house is specified, the log message cannot be delivered or the notification cannot be sent', 'Clarified or changed', 'v5 wording conditions use on logging; v6 states that access proceeds when logging or notification fails; applies to this connector only', 'S-IDS5; S-IDS6'),
]
CASES2 = [
 ('X10', 'A-BHS', 'Host-protective terms stronger in a contract', 'Licence protects BHS use broadly but sets almost no limits on users; source-protective term stronger on 3 dimensions, host on 2', 'Contradiction', 'Licence drafted mainly to secure the manufacturer\'s own use; outbound duties left to statute', 'Level D contract', 'Contracts do not uniformly favour the host on every dimension; verification still absent inbound', 'Qualifies'),
 ('X11', 'A-MCT', 'Asymmetry requires drafting authority of the host', 'Commission template drafted outside the relationship to implement the Data Act gives the holder entitlement documentation and an optional trade-secret security audit over the user and gives the user no verification right over the holder', 'Mechanism test', 'Directional difference in written verification rights without manufacturer drafting; confounded with the statutory allocation of duties', 'Level F template', 'Consistent with the copy-holding condition; does not separate it from statutory role allocation', 'Refines'),
 ('X12', 'A-FXBASF; A-FXPAC', 'Customer-side hosting or inspection should show different governance', 'Demonstrators name parties and directions but state no governance terms', 'Indeterminate', 'Project booklet describes technology, not terms', 'Level C report', 'Cannot discriminate mechanisms', 'Indeterminate'),
 ('X13', 'Catena-X (EDC)', 'Usage control lets the provider enforce use after transfer', 'Onboarding guide: usage policies not technically enforceable; legal enforcement is the only viable option; exchange steps logged on both sides', 'Qualification', 'Technical status as stated in 2023', 'Level F guidance', 'Provider control limited to access and exchange records; use after receipt governed by contract', 'Qualifies'),
]
TECH2 = [
 ('EDC access policy', 'Catena-X (2023 guide)', 'Access policies (BPN, membership)', 'Yes', 'No', 'Before provision', 'Not stated', 'Exchange steps logged', 'No', 'Not applicable', 'S-CXONB', 'Guidance only', 'Controls who receives data'),
 ('EDC usage policy', 'Catena-X (2023 guide)', 'Usage policies (duration, role, purpose, text)', 'No', 'No', 'Contractual only', 'Not applicable', 'Contract snapshots stored on both sides', 'No', 'Consumer bound by contract', 'S-CXONB', 'Guidance only', 'Not technically enforceable as of 2023'),
 ('IDS architecture', 'Position paper v3.0', 'Obligations at consumer', 'Provisions only', 'Obligations', 'Runtime', 'Not stated', 'Clearing house planned', 'Not stated', 'Requires trusted receiving system', 'S-IDSPP', 'Concept', 'Obligations cannot be ensured by the providing server'),
]

FLOWS2 = [
 ('F-BHS-1', 'A-BHS', 'Customer corrugator', 'BHS', 'IN', 'Machine data', 'Original and derived', 'Operation, development, training', 'On-site, VPN or cloud', 'Licence 1.3; 5.1', 'Technical and organisational measures', 'Affiliates and contractors (5.2)', 'Contractually authorised', 'S-BHS 5.1-5.2'),
 ('F-MAN-1', 'A-MAN', 'Customer vehicle', 'MAN and affiliates', 'IN', 'Product and related service data', 'Original and derived', 'Listed purposes incl. algorithm training', 'Telematics', 'EULA 4.1; 4.3', 'Not stated', 'Third parties bound to purposes (4.2)', 'Contractually authorised', 'S-MAN104 4.1-4.3'),
 ('F-MAN-2', 'A-MAN', 'Customer', 'Subsequent user', 'OUT', 'Removable data and user rights', 'Original', 'Transfer of the vehicle', 'Not stated', 'EULA 5.2', 'Technical protection measures (4.5)', 'Subsequent user signs with MAN', 'Contractually required', 'S-MAN104 5.2'),
 ('F-MPP-1', 'A-MPP', 'Customer product', 'Data holder', 'IN', 'Product data', 'Original and derived', 'Listed purposes; AI training', 'Not stated', 'Agreement 4.1', 'Not stated', 'Distributors, suppliers, service providers', 'Contractually authorised', 'S-MPP 4.1'),
 ('F-MPP-2', 'A-MPP', 'Data holder', 'User and third parties', 'OUT', 'Product data incl. trade secrets', 'Original', 'Any lawful purpose within limits', 'Not stated', 'Agreement 6-7', 'Access log for representatives', 'Written agreement to limits', 'Contractually authorised', 'S-MPP 6-7'),
 ('F-CXQ-1', 'A-CXQMS', 'OEM', 'Supplier', 'ECO', 'Fleet diagnostic, claim and vehicle data; quality tasks', 'Original', 'Quality analysis', 'EDC', 'Data Exchange Governance; CX-0123', 'Mandatory framework and purpose policy', 'One-up/one-down', 'Technically specified', 'S-CX0123 2.1.2'),
 ('F-CXQ-2', 'A-CXQMS', 'Supplier', 'OEM', 'ECO', 'Part analyses; manufactured parts quality information', 'Original', 'Quality analysis', 'EDC', 'Data Exchange Governance; CX-0123', 'Mandatory framework and purpose policy', 'One-up/one-down', 'Technically specified', 'S-CX0123 2.1.2'),
 ('F-DFA-1', 'A-DFA', 'Machine user', 'Fidia', 'IN', 'Sensor and CNC data', 'Original', 'Lifetime and maintenance prescriptions', 'Data space; DGS Digital Lake', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-DFA'),
 ('F-DFA-2', 'A-DFA', 'Fidia', 'Machine user', 'OUT', 'Component lifetime information; prescriptions', 'Derived', 'Maintenance decisions', 'Data space', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-DFA'),
 ('F-FX-1', 'A-FXBASF', 'BASF', 'TÜV SÜD', 'ECO', 'Equipment master data', 'Original', 'Inspection', 'AASX exchange', 'Not stated', 'Not stated', 'Inspection results returned', 'Pilot or test', 'S-FX p. 15'),
 ('F-FX-2', 'A-FXPAC', 'Uhlmann', 'Bayer and partners', 'OUT', 'Released machine asset data', 'Original', 'Handover and inspection', 'AAS via ID-Link', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-FX p. 12'),
 ('F-SIT-1', 'A-SITRA', 'Battery and machinery value-chain participants', 'Other participants', 'ECO', 'Battery health, maintenance, spare parts, Scope 3 data', 'Original', 'Battery passport', 'IOXIO data brokerage; QR codes', 'Not stated', 'Not stated', 'Not stated', 'Pilot or test', 'S-SITRA'),
]

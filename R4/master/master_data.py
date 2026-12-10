"""Master research database for JEIM R4: hand-coded records from sources read on 9-10 December 2026.

Every record cites the source text inspected (via the WebFetch tool unless stated). Absence codes
("Silent") rest on that reading. No record is synthetic. Coder: Claude (AI assistant) on behalf of the
author; no independent human coder.
"""

ACCESS = '2026-12-10'

# ------------------------------------------------------------------ Table A: sources
# evidence classes: A independent operational; B reported operational with identifiable participants;
# C real-data pilot or demonstration; D contractual authorisation or requirement (incl. statutory notices);
# E technical specification; F ecosystem governance requirement; G proposed or planned; H inference needing corroboration
SOURCES = [
 # id, title, organisation, type, pub_date, effective, version, jurisdiction, url, manifest_id, class, include, exclusion_reason, scope, locators, limitations
 ('S-KOM', 'Komatsu Telematics Terms and Conditions', 'Komatsu', 'Terms and data licence', '2025-09-09', '2025-09-09', 'v1', 'EU', 'https://www.komatsu.eu/-/media/projects/komatsu/komtrax-legal-documents/telematics-terms-and-conditions.ashx', '51', 'D', 'Included', '', 'Customer telematics data; Komatsu data', 'Arts 4, 5, 6, 8, 11', 'Two URLs serve v1 renditions with different checksums (manifest 50, 51); treated as one version'),
 ('S-VTR', 'Data Sharing Agreement SW45236369/4', 'Volvo Trucks', 'Data sharing agreement', '2025-07-01', '2025-07-01', 'v1', 'EU (Swedish law)', 'https://www.volvotrucks.com/content/dam/volvo-trucks/markets/global/data-act/volvo-trucks-data-sharing-agreement-2025-english.pdf', '57', 'D', 'Included', '', 'User and third-party access to Volvo-held data', 'cl. 2.4-2.9, 6, 7.4, 9; Annex 1', 'Governs one direction only'),
 ('S-ABBL', 'Data Use License Agreement (Data Act data access clause)', 'ABB', 'Data licence template', '', '', '9AKK108471A5039 rev B', 'EU', 'https://library.e.abb.com/public/b4f3ed5be52b450b8ca7908b3757f21e/9AKK108471A5039_en_B_Data%20Act%20DataAccessClause.pdf', '35', 'D', 'Included', '', 'Customer licence to ABB', 'cl. 1.1-1.5', 'No date printed; one direction'),
 ('S-ABBDP', 'Information Notice on ABB Ability Digital Powertrain Monitoring', 'ABB (ABB Oy)', 'Pre-contractual notice', '2025-09-10', '', '3AXD50001381073 Rev A', 'EU', 'https://library.e.abb.com/public/34491ab2e45a4161b3b426bdc379016f/EN_A_EU%20Data%20Act%20Information%20Notice%20on%20Digital%20Powertrain%20monitoring.pdf', '33', 'D', 'Included', '', 'Related service data of Digital Powertrain', 'Notice sections 1-7', 'Refers to separate product notices for product data'),
 ('S-ABBMC', 'EU Data Act Information Notice for Related Services, My Control System', 'ABB (ABB Ltd)', 'Pre-contractual notice', '2025-09-11', '', '7PAA021750 Rev A', 'EU', 'https://library.e.abb.com/public/79decfe13e014562a6cb8423792cd9f9/7PAA021750_en_A_EU%20DATA%20ACT%20-%20Information%20Notice%20for%20Related%20Services%2C%20My%20Control%20System.pdf', '34', 'D', 'Included', '', 'Related service data of My Control System', 'Notice sections 1-7', 'Third-party terms (DRLA) not published'),
 ('S-SAN', 'General terms and conditions for digital services', 'Sandvik', 'Service terms', '2025-05', '', 'v1.0', 'EU', 'https://portal.sandvik/en/about-the-portal/terms-and-conditions-of-use/general-terms-and-conditions-for-digital-services/', '40', 'D', 'Included', '', 'Digital services input, output and RM data', 'cl. 13, 16, 17, 23, 31', ''),
 ('S-KALN', 'Information of EU Data Act for Users (Data Notice)', 'Kalmar', 'Data notice', '', '2025-09-12', '', 'EU', 'https://www.kalmarglobal.com/legal-notice/eu-data-act/', 'KAL', 'D', 'Included', '', 'Connected product data', 'Notice headings', 'Same notice earlier read at new.kalmarglobal.com (manifest 37 failed)'),
 ('S-KALA', 'Data Annex (Kalmar and Bromma product data terms)', 'Kalmar', 'Contract annex', '', '2025-09-12', '', 'EU', 'https://www.kalmarglobal.com/4a652a/globalassets/footer/kalmar_data-annex.pdf', 'KALANN', 'D', 'Included', '', 'Product data under customer agreements', 'Sections 2-31', 'Takes precedence over the Kalmar notice for the arrangement (contract over notice)'),
 ('S-CAT', 'Third Party Guidelines (Cat Digital)', 'Caterpillar', 'Ecosystem guidelines', '', '', '', 'Global', 'https://digital.cat.com/node/824', '14', 'D', 'Included', '', 'Caterpillar and dealer data released to third parties', 'Guideline headings', 'Governs one direction only'),
 ('S-BAU', 'Pre-contractual information pursuant to Article 3(2) and (3) of the Data Act', 'BAUER Maschinen', 'Pre-contractual notice', '', '', '', 'EU', 'https://equipment.bauer.de/en/media/7064/download', '', 'D', 'Included', '', 'Related services data', 'Related services c, d, g, h', 'Title rendered descriptively; check exact title'),
 ('S-DUR', 'Pre-contractual information on the connected product Dürr SOMAC (Article 3(2))', 'Dürr Systems', 'Pre-contractual notice', '', '', '', 'EU', 'https://www.durr.com/fileadmin/durr.com/01_Products/12_Software_Controls/DXQ/duerr-precontractual-obligations-connected-product-duerr-somac.pdf', '', 'D', 'Included', '', 'Product data', 'Sections 2e, 4, 5a-5d', 'Title rendered descriptively; check exact title'),
 ('S-IDW', 'Pre-contractual information', 'idealworks', 'Pre-contractual notice', '2025-09-01', '', '', 'EU', 'https://idealworks.com/en/legal/pre-contractual-information', '', 'D', 'Included', '', 'Robot product data', 'Sections 3.1, 4, 7', 'BMW Group affiliation not verified'),
 ('S-WJD', 'FAQ John Deere Operations Center Construction', 'Wirtgen Group', 'Customer support FAQ', '', '', '', 'US', 'https://www.wirtgen-group.com/en-us/parts-and-service/connected-support/faq-john-deere-operations-center-tm/', '59', 'D', 'Included (configuration only)', '', 'Platform access administration', 'FAQ items', 'Too little governance content for dimension coding'),
 ('S-DEEREEU', 'Data Services', 'John Deere', 'Data statement', '', '', '', 'EU', 'https://www.deere.eu/en-eu/privacy-data/data-services', '49', 'D', 'Excluded', 'Page body not rendered (script only); content could not be read', '', '', ''),
 ('S-CXDEG24', 'Data Exchange Governance', 'Catena-X Automotive Network e.V.', 'Ecosystem rulebook', '2024-06-07', '', '1.0', 'EU (German law)', 'https://protected-files.catena-x.net/240607_Catena-X_Data_Exchange_Governance_v1.0.pdf', '41', 'F', 'Included', '', 'All Catena-X participants', 'Sections 1-2.5', 'Bracketed placeholder text in sections 2.4'),
 ('S-CXDEG25', 'Data Exchange Governance', 'Catena-X Automotive Network e.V.', 'Ecosystem rulebook', '2025-09-30', '', '1.0', 'EU (German law)', 'https://catenax-ev.github.io/assets/files/2025_09_DataExchangeGovernance-af1ce45a80cea1b10e539de280430d96.pdf', '6', 'F', 'Included', '', 'All Catena-X participants', 'Sections 1-2.6', 'Bracketed placeholders remain (scope of usage rights; return/deletion)'),
 ('S-CXCON', 'How to conclude data exchange contracts', 'Catena-X Automotive Network e.V.', 'Ecosystem rulebook', '2024-10-31', '', '1.2', 'EU', 'https://catenax-ev.github.io/docs/regulatory-framework/10000ft/data-exchange-contracts', '11', 'F', 'Included', '', 'Contract formation via connectors', 'Page sections', ''),
 ('S-CX0152', 'CX-0152 Policy Constraints for Data Exchange', 'Catena-X Automotive Network e.V.', 'Technical standard', '', '', '1.2.0 (CX-Neptune)', 'EU', 'https://catenax-ev.github.io/docs/standards/CX-0152-PolicyConstrainsForDataExchange', '12', 'E', 'Included', '', 'Access and usage policy constraints', 'Standard sections', 'No date printed'),
 ('S-DCM', 'Demand and Capacity Management KIT, adoption view', 'Eclipse Tractus-X', 'Technical specification', '', '', '26.03', 'Open source', 'https://eclipse-tractusx.github.io/docs-kits/26.03/kits/demand-and-capacity-management-kit/adoption-view/overview/', '19', 'E', 'Included', '', 'Customer-supplier demand and capacity exchange', 'Overview; policy table', 'Release 25.12 not retrievable; no historical comparison made'),
 ('S-IDS5', 'Dataspace Connector Usage Control (v5)', 'International Data Spaces Association', 'Technical documentation', '', '', 'v5', 'Open source', 'https://international-data-spaces-association.github.io/DataspaceConnector/Documentation/v5/UsageControl', '27', 'E', 'Included', '', 'Policy classes supported by the connector', 'Policy table', 'No provider/consumer split stated'),
 ('S-IDS6', 'Dataspace Connector Usage Control (v6)', 'International Data Spaces Association', 'Technical documentation', '', '', 'v6', 'Open source', 'https://international-data-spaces-association.github.io/DataspaceConnector/Documentation/v6/UsageControl', '28', 'E', 'Included', '', 'Policy classes; enforcement location; failure behaviour', 'Policy and pattern tables', ''),
 ('S-IDSRB', 'IDSA Rulebook section 105: Policies', 'International Data Spaces Association', 'Ecosystem rulebook', '', '', '', 'Global', 'https://kb.internationaldataspaces.org/external/rulebook/105_Policies/', '32', 'F', 'Included', '', 'Usage policy enforcement responsibilities', 'Section 105', 'No version printed'),
 ('S-SCSN', 'Smart Connected Supplier Network use case', 'International Data Spaces Association', 'Association use-case description', '2024-08-05', '', '', 'Netherlands', 'https://internationaldataspaces.org/usecases/smart-connected-supplier-network/', '29', 'B', 'Included', '', 'Supplier network governance', 'Page', 'Association description; not independent'),
 ('S-BMWCX', 'BMW Group: Catena-X connects digital supply chains', 'BMW Group', 'Corporate publication', '2025-12-11', '', '', 'Global', 'https://www.bmwgroup.com/en/news/general/2025/catena-x-connects-digital-supply-chains.html', '44', 'B', 'Included', '', 'Procurement requirement; blocking notification; certificates', 'Article', 'Corporate report; manifest download failed but page read directly'),
 ('S-CXQM', 'Catena-X success story: quality management', 'Catena-X Automotive Network e.V.', 'Association case report', '', '', '', 'EU', 'https://catena-x.net/success-stories/quality-management/', '3', 'B', 'Included', '', 'BMW fleet data to suppliers', 'Page', 'Association report; no go-live date'),
 ('S-CXKOL', 'Catena-X success story: certified production (Koller)', 'Catena-X Automotive Network e.V.', 'Association case report', '2025-04-16', '', '', 'EU', 'https://catena-x.net/success-stories/certified-production/', '2', 'C', 'Included', '', 'Koller-BMW traceability test', 'Page', 'Direction of exchange not stated'),
 ('S-BMWPCF', 'BMW Group enters next phase with Catena-X: carbon measurements', 'BMW Group', 'Corporate press release', '2024-04-24', '', '', 'EU', 'https://newsroom.bmwgroup.com/global/bmw-group-enters-next-phase-with-catena-x-carbon-measurements-from-raw-material-through-to-end-product-modelled-in-a-data-chain-for-the-first-time', '39', 'C', 'Included', '', 'BMW-Covestro PCF pilot', 'Release', 'Direction not stated; APAC copy (manifest 38) is a duplicate'),
 ('S-FLEX', 'Flex pilots Catena-X-based data exchange for global automakers', 'Flex', 'Corporate publication', '2026-06-04', '', '', 'Global', 'https://flex.com/resources/flex-pilots-catena-x-based-data-exchange-for-global-automakers', '25', 'C', 'Included', '', 'Authentication and PCF data pilot', 'Article', 'Participant report'),
 ('S-TSYS', 'From supplier onboarding to global scale: advancing trusted dataspaces in Asia', 'Deutsche Telekom / T-Systems', 'Corporate publication', '2025-12-23', '', '', 'China; Japan', 'https://dih.telekom.com/en/from-supplier-onboarding-to-global-scale-advancing-trusted-dataspaces-in-asia', '16', 'C', 'Included', '', 'BASF/CAAM certificate management pilot', 'Article', 'Around 50 companies are pilot participants, not observations'),
 ('S-HNK', 'Supplier Guide: Battery Pass Data Sharing with Henkel', 'Cofinity-X', 'Technical user guide', '', '', '', 'EU', 'https://userguide.cofinity-x.com/en/articles/867245-supplier-guide-battery-pass-data-sharing-with-henkel', '43', 'E', 'Included', '', 'Supplier-to-Henkel battery pass exchange', 'Guide steps', 'Read to character 100,000 of 156,783'),
]
# sources in the author's manifest that were not read in this revision, with reasons
NOT_READ = [
 ('1', 'CX Operating Model v2.1', 'Removed as dependency by author; 404 at source'),
 ('4', 'Catena-X CAF Handbook', 'Certification handbook; not needed for coded claims; not read'),
 ('5', 'Catena-X Onboarding Guide', 'Guidance; not read'),
 ('7', 'CX-0123 Quality Use Case Standard', 'Not read in this revision'),
 ('8', 'CX-0131 Circularity Core', 'Not read in this revision'),
 ('9', 'CX-0136 Use Case PCF', 'Not read in this revision'),
 ('10', 'Catena-X governance framework page', 'Not read in this revision'),
 ('13', 'CX-0163 Special Characteristics', 'Not read in this revision'),
 ('15', 'Digital Factory Alliance machine-tool use case', 'Not read in this revision'),
 ('17', 'Modular production onboarding survey', 'Survey of unknown sample; excluded from evidence'),
 ('18', 'DCM KIT 25.12', 'Not retrievable; no historical DCM comparison made'),
 ('20', 'DCM business process 26.09', 'Not read; 26.03 overview used'),
 ('21', 'PCF exchange KIT', 'Not read in this revision'),
 ('22', 'Material accounting KIT', 'Not read in this revision'),
 ('23', 'KIT master data overview', 'Not read in this revision'),
 ('24', 'Factory-X demonstrator booklet', 'Virtual demonstrator (class G); not read in this revision'),
 ('26', 'CX-0135 Company Certificate Management', 'Not read in this revision'),
 ('30', 'IDSA position paper on usage control', 'Not read in this revision'),
 ('31', 'IDSA rulebook index', 'Index page; section 105 read instead'),
 ('36', 'Data Space 4.0 maturity model', 'Project deliverable; not read'),
 ('38', 'BMW PCF press release (APAC copy)', 'Duplicate of manifest 39'),
 ('42', 'think-it BMW case study', 'Vendor case study; not read in this revision'),
 ('45', 'Manufacturing-X programme', 'Programme description (class G); not read'),
 ('46', 'Cofinity-X use case explorer', 'Catalogue page; not read'),
 ('47', 'John Deere US data services', 'Not read in this revision'),
 ('48', 'John Deere privacy updates', 'Personal-data notice; out of scope'),
 ('50', 'Komatsu telematics terms (second URL)', 'Same version v1 as manifest 51'),
 ('52', 'MDPI Sensors article', 'Academic article; not an industrial source'),
 ('53', 'OECD ICIO page', 'ICIO removed from the analysis'),
 ('54', 'Siemens Advanta BMW case', 'Vendor case study; not read in this revision'),
 ('55', 'Sitra digital product passports', 'Pilot design (class G); not read'),
 ('56', 'Volvo CE Data Sharing Agreement', 'Removed as dependency by author; 404 at source; Volvo Trucks agreement not substituted'),
 ('58', 'Wirtgen privacy policy', 'Personal-data notice; out of scope'),
]

# ------------------------------------------------------------------ Table B: arrangements
# id, organisations, industry, application, configuration, provider, recipient, infrastructure operator, contracting parties,
# hosting, data-holder configuration, deployment evidence, sources, independence group
ARRANGEMENTS = [
 ('A-KOM', 'Komatsu; customers; Komatsu affiliates, dealers and third parties', 'Construction and mining equipment', 'Telematics, remote monitoring', 'Manufacturer-controlled', 'Customer equipment', 'Komatsu', 'Komatsu', 'Komatsu and customer', 'Komatsu systems and processors', 'Manufacturer is data holder', 'None in source (terms only)', 'S-KOM', 'KOMATSU'),
 ('A-VTR', 'Volvo Trucks; users; third-party recipients', 'Trucks', 'Data access for users and third parties', 'Manufacturer-controlled', 'Volvo Trucks', 'User; third party', 'Volvo Trucks', 'Volvo, user, recipient', 'Volvo systems', 'Manufacturer is data holder', 'None in source', 'S-VTR', 'VOLVO-GROUP'),
 ('A-ABBL', 'ABB; customers', 'Industrial automation and electrification', 'Data licence to manufacturer', 'Manufacturer-controlled', 'Customer equipment', 'ABB and sublicensees', 'ABB', 'ABB and customer', 'Not stated', 'Manufacturer licensee', 'None in source', 'S-ABBL', 'ABB'),
 ('A-ABBDP', 'ABB Oy; users of Digital Powertrain Monitoring', 'Industrial drives and motors', 'Condition monitoring', 'Manufacturer-controlled', 'Customer sensors', 'ABB', 'ABB', 'Not stated', 'ABB cloud', 'Manufacturer is data holder', 'None in source', 'S-ABBDP', 'ABB'),
 ('A-ABBMC', 'ABB Ltd; users of My Control System; named platforms', 'Process automation', 'Lifecycle services', 'Manufacturer-controlled', 'Customer control system', 'ABB; ServIS, Snowflake, Salesforce', 'ABB', 'Not stated', 'Device, edge or cloud by deployment', 'Manufacturer is data holder', 'None in source', 'S-ABBMC', 'ABB'),
 ('A-SAN', 'Sandvik; purchasers; service providers', 'Mining and rock equipment', 'Digital services and remote monitoring', 'Manufacturer-controlled', 'Customer equipment', 'Sandvik', 'Sandvik', 'Sandvik and purchaser', 'Sandvik systems', 'Manufacturer is data holder', 'None in source', 'S-SAN', 'SANDVIK'),
 ('A-KAL', 'Kalmar or Bromma; customers; data recipients', 'Cargo handling equipment', 'Product data access and use', 'Configurable data holder (manufacturer, customer or third party)', 'Customer equipment', 'Kalmar; user-designated recipients', 'Kalmar, customer or third party', 'Kalmar and customer', 'Servers controlled by Kalmar, the customer or a third party', 'Data holder may be Kalmar, the customer or a third party', 'None in source', 'S-KALA; S-KALN', 'KALMAR'),
 ('A-CAT', 'Caterpillar; dealers; third parties', 'Construction and mining equipment', 'Third-party access to Cat digital data', 'Manufacturer-controlled', 'Caterpillar and dealers', 'Third parties', 'Caterpillar', 'Caterpillar, dealers, third parties', 'Not stated', 'Manufacturer and dealers hold data', 'None in source', 'S-CAT', 'CATERPILLAR'),
 ('A-BAU', 'BAUER Maschinen; users', 'Foundation equipment', 'Related services', 'Manufacturer-controlled', 'Customer equipment', 'BAUER', 'BAUER', 'Not stated', 'BAUER and cloud providers', 'Manufacturer is data holder', 'None in source', 'S-BAU', 'BAUER'),
 ('A-DUR', 'Dürr Systems; users of SOMAC', 'Painting systems', 'Product data access', 'Customer-hosted', 'Customer equipment', 'Customer only', 'Customer', 'Not stated', 'Local; not on remote servers', 'Dürr states it is not the data owner', 'None in source', 'S-DUR', 'DURR'),
 ('A-IDW', 'idealworks; users', 'Intralogistics robots', 'Product data access', 'Manufacturer-controlled', 'Customer robots', 'idealworks', 'idealworks', 'Not stated', 'Not stated', 'Manufacturer is data holder', 'None in source', 'S-IDW', 'IDEALWORKS'),
 ('A-WJD', 'Wirtgen Group; John Deere; customers; partners', 'Road construction equipment', 'Fleet platform access', 'Customer-administered access on manufacturer platform', 'Customer machines', 'Customer organisation and its partners', 'John Deere platform', 'Not stated', 'Cloud application', 'Customer administrator adds partners', 'None in source', 'S-WJD', 'WIRTGEN-DEERE'),
 ('A-CXDCM', 'Catena-X customers and suppliers', 'Automotive', 'Demand and capacity management', 'Ecosystem-governed bilateral', 'Customer (demand); supplier (capacity)', 'Supplier (demand); customer (capacity)', 'Each party runs its connector', 'Bilateral under Data Exchange Governance', 'Each party', 'Each sender holds its data', 'Specification only', 'S-DCM; S-CXDEG25; S-CX0152', 'CATENA-X'),
 ('A-CXQM', 'BMW; Bosch; DENSO; Schaeffler; four unnamed suppliers', 'Automotive', 'Quality management', 'Ecosystem-governed bilateral', 'BMW (fleet data)', 'Suppliers', 'Each party', 'Not stated', 'Each party', 'Each partner retains control (reported)', 'Reported operational (B)', 'S-CXQM', 'CATENA-X'),
 ('A-CXKOL', 'Koller Kunststofftechnik; German Edge Cloud; BMW', 'Automotive', 'Traceability', 'Ecosystem-governed bilateral', 'Not stated', 'Not stated', 'Certified application provider', 'Not stated', 'Not stated', 'Not stated', 'Test; productive connection planned from 2025 (C)', 'S-CXKOL', 'CATENA-X'),
 ('A-CXPCF', 'BMW Plant Landshut; Covestro; Siemens', 'Automotive', 'Product carbon footprint', 'Ecosystem-governed bilateral', 'Not stated', 'Not stated', 'Siemens certified application', 'Not stated', 'Not stated', 'Not stated', 'Pilot with real plant data (C)', 'S-BMWPCF', 'CATENA-X'),
 ('A-CXFLEX', 'Flex; BMW', 'Automotive electronics', 'Authentication; PCF', 'Ecosystem-governed bilateral', 'Flex sites', 'Vehicle assembly plants', 'Not stated', 'Not stated', 'Not stated', 'Not stated', 'Multiregional pilot (C)', 'S-FLEX', 'CATENA-X'),
 ('A-CXHNK', 'Henkel; battery-material suppliers', 'Chemicals; batteries', 'Battery passport', 'Ecosystem-governed bilateral', 'Supplier', 'Henkel', 'Supplier connector and registry', 'Contract definition set by supplier', 'Supplier', 'Supplier is data provider', 'Specification (E)', 'S-HNK', 'CATENA-X'),
 ('A-CXBMWP', 'BMW; suppliers', 'Automotive', 'Supplier onboarding and certificates', 'Ecosystem-governed with OEM procurement requirement', 'Suppliers', 'BMW and network partners', 'Catena-X', 'Not stated', 'Not stated', 'Not stated', 'Requirement reported since April 2025; certificate sharing planned (B, G)', 'S-BMWCX', 'CATENA-X'),
 ('A-CNTRUST', 'T-Systems; BASF; CAAM; about 50 Chinese automotive companies', 'Automotive', 'Certificate management', 'Ecosystem-governed (local data space)', 'Not stated', 'Not stated', 'T-Systems', 'Not stated', 'Local Chinese infrastructure', 'Not stated', 'Pilot (C)', 'S-TSYS', 'CN-TRUSTED-DS'),
 ('A-SCSN', 'About 300 manufacturers; 10 service providers', 'Manufacturing supply chains', 'Orders, forecasts, drawings, measurement data', 'Decentralised foundation-governed network', 'Multiple', 'Multiple', 'Participants\' IDS connectors; foundation runs broker, CA and DAPS', 'Agreements chaired by non-profit foundation', 'Each participant', 'No central entity controlling the data (reported)', 'Reported live (B)', 'S-SCSN', 'SCSN'),
]

# ---- second expansion
from master_expansion import SOURCES2, ARRANGEMENTS2, ARCHIVE_STATUS  # noqa: E402
SOURCES = SOURCES + SOURCES2
ARRANGEMENTS = ARRANGEMENTS + ARRANGEMENTS2
_READ_NOW = {'4': 'S-CXCAF', '5': 'S-CXONB', '7': 'S-CX0123', '8': 'S-CX0131', '9': 'S-CX0136', '10': 'S-CXGOV',
             '13': 'S-CX0163', '15': 'S-DFA', '17': 'S-MODPROD', '20': 'S-DCMBP', '21': 'S-PCFKIT', '22': 'S-MATKIT',
             '23': 'S-KITMD', '24': 'S-FX', '26': 'S-CX0135', '30': 'S-IDSPP', '31': 'S-IDSRBI', '36': 'S-DS40',
             '42': 'S-THINKIT', '45': 'S-MX', '46': 'S-CFXUC', '47': 'S-DEEREUS', '48': 'S-DEEREPU', '52': 'S-MDPI',
             '54': 'S-SIEMENS', '55': 'S-SITRA', '58': 'S-WIRPP'}
_INC = {s[0]: s[11] for s in SOURCES}
ARCHIVE_RESOLUTION = []
for _m, _t, _r in NOT_READ:
    if _m in _READ_NOW:
        _sid = _READ_NOW[_m]
        ARCHIVE_RESOLUTION.append((_m, _t, 'Accessed at original URL 10 Dec 2026', _sid, _INC[_sid]))
    else:
        ARCHIVE_RESOLUTION.append((_m, _t, ARCHIVE_STATUS.get(_m, _r), '', 'Not coded'))
NOT_READ = []

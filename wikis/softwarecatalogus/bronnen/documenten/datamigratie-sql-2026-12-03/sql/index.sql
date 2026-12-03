-- Indexen op csv_koppelingen
-- index op product_version_id_1
DROP INDEX IF EXISTS idx_koppelingen_product_version_id_1 ON csv_koppelingen;
CREATE INDEX idx_koppelingen_product_version_id_1 
  ON csv_koppelingen(product_version_id_1(100));

-- index op product_version_id_2
DROP INDEX IF EXISTS idx_koppelingen_product_version_id_2 ON csv_koppelingen;
CREATE INDEX idx_koppelingen_product_version_id_2 
  ON csv_koppelingen(product_version_id_2(100));

-- index op product_version_id_2
DROP INDEX IF EXISTS idx_koppelingen_connection_id ON csv_koppelingen;
CREATE INDEX idx_koppelingen_connection_id 
  ON csv_koppelingen(connection_id (100));


-- Indexen op node_external_component
-- index op uuid
DROP INDEX IF EXISTS idx_node_external_component_uuid ON node_external_component;
CREATE INDEX idx_node_external_component_uuid 
  ON node_external_component(uuid(100));

-- index op field_guid
DROP INDEX IF EXISTS idx_node_external_component_field_guid ON node_external_component;
CREATE INDEX idx_node_external_component_field_guid 
  ON node_external_component(field_guid(100));

-- Indexen op csv_leveranciers_pakketten
-- verwijder en maak samengestelde index op genormaliseerde kolommen
DROP INDEX IF EXISTS idx_leveranciers_pakketversie_comb ON csv_leveranciers_pakketten;
CREATE INDEX idx_leveranciers_pakketversie_comb 
  ON csv_leveranciers_pakketten (
    leverancier_naam(100),
    pakket_naam(100),
    pakketversie_naam(100)
  );

-- index op pakketversie_ondersteunde_technologien
DROP INDEX IF EXISTS idx_leveranciers_technologie ON csv_leveranciers_pakketten;
CREATE INDEX idx_leveranciers_technologie 
  ON csv_leveranciers_pakketten (
    pakketversie_ondersteunde_technologien(100)
  );

-- index op referentiecomponent_id_leverancier
DROP INDEX IF EXISTS idx_leveranciers_ref_id ON csv_leveranciers_pakketten;
CREATE INDEX idx_leveranciers_ref_id 
  ON csv_leveranciers_pakketten (
    referentiecomponent_id_leverancier(100)
  );

-- Indexen op csv_externe_pakketten
-- samengestelde index op genormaliseerde naamvelden
DROP INDEX IF EXISTS idx_externe_pakketversie_comb ON csv_externe_pakketten;
CREATE INDEX idx_externe_pakketversie_comb 
  ON csv_externe_pakketten (
    leverancier_naam(100),
    pakket_naam(100),
    pakket_versie(100)
  );

-- index op pakket_id
DROP INDEX IF EXISTS idx_externe_pakket_id ON csv_externe_pakketten;
CREATE INDEX idx_externe_pakket_id 
  ON csv_externe_pakketten (
    pakket_id(100)
  );

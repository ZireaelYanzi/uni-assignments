DROP TABLE IF EXISTS income CASCADE;
DROP TABLE IF EXISTS population CASCADE;
DROP TABLE IF EXISTS schools CASCADE;
DROP TABLE IF EXISTS stops CASCADE;
DROP TABLE IF EXISTS businesses CASCADE;
DROP TABLE IF EXISTS sa2_regions CASCADE;

CREATE TABLE sa2_regions (
    SA2_CODE21 VARCHAR(50) PRIMARY KEY,
    SA2_NAME21 VARCHAR(255),
    SA4_CODE21 VARCHAR(50),
    SA4_NAME21 VARCHAR(255),
    geometry GEOMETRY(Geometry, 4283) 
);
CREATE INDEX sa2_geom_idx ON sa2_regions USING GIST (geometry);

CREATE TABLE businesses (
    sa2_code VARCHAR(50) REFERENCES sa2_regions(SA2_CODE21),
    sa2_name VARCHAR(255),
    industry_name VARCHAR(255),
    total_businesses INTEGER
);
CREATE INDEX businesses_sa2_idx ON businesses (sa2_code);

CREATE TABLE stops (
    stop_id VARCHAR(50) PRIMARY KEY,
    stop_name VARCHAR(255),
    geometry GEOMETRY(Point, 4283)
);
CREATE INDEX stops_geom_idx ON stops USING GIST (geometry);

CREATE TABLE schools (
    USE_ID VARCHAR(50) PRIMARY KEY,
    geometry GEOMETRY(MultiPolygon, 4283) 
);
CREATE INDEX schools_geom_idx ON schools USING GIST (geometry);

CREATE TABLE population (
    sa2_code VARCHAR(50) PRIMARY KEY REFERENCES sa2_regions(SA2_CODE21),
    sa2_name VARCHAR(255),
    total_people INTEGER,
    young_people INTEGER
);

CREATE TABLE income (
    sa2_code21 VARCHAR(50) PRIMARY KEY REFERENCES sa2_regions(SA2_CODE21),
    sa2_name21 VARCHAR(255),
    median_income NUMERIC
);

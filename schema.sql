CREATE DATABASE IF NOT EXISTS patch_management;

USE patch_management;

-- Engineering Teams table
CREATE TABLE EngineeringTeams (
    Team_ID INT AUTO_INCREMENT PRIMARY KEY,
    Team_Name VARCHAR(100) NOT NULL,
    Manager_Name VARCHAR(100),
    Team_Description TEXT
) ENGINE=InnoDB;

-- Systems table
CREATE TABLE Systems (
    System_ID INT AUTO_INCREMENT PRIMARY KEY,
    Team_ID INT NOT NULL,
    System_Name VARCHAR(100) NOT NULL,
    VendorName VARCHAR(100),
    FOREIGN KEY (Team_ID)
        REFERENCES EngineeringTeams(Team_ID)
) ENGINE=InnoDB;

-- Patches table
CREATE TABLE Patches (
    Patch_ID INT AUTO_INCREMENT PRIMARY KEY,
    System_ID INT NOT NULL,
    Patch_Name VARCHAR(150) NOT NULL,
    Severity VARCHAR(20),
    FOREIGN KEY (System_ID)
        REFERENCES Systems(System_ID),
    CHECK (Severity IN (
        'Low', 'Medium', 'High', 'Critical'
    ))
) ENGINE=InnoDB;

-- Patch Deployments table
CREATE TABLE PatchDeployments (
    Deployment_ID INT AUTO_INCREMENT PRIMARY KEY,
    Patch_ID INT NOT NULL,
    Deployment_Status VARCHAR(20) NOT NULL,
    Deployment_Date DATE,
    FOREIGN KEY (Patch_ID)
        REFERENCES Patches(Patch_ID),
    CHECK (Deployment_Status IN (
        'Pending', 'Successful', 'Failed', 'Deferred'
    ))
) ENGINE=InnoDB;

-- STAGE 3: Index for date range reports
CREATE INDEX idx_deployment_date
ON PatchDeployments(Deployment_Date);

-- STAGE 3: Composite index for status and date reports
CREATE INDEX idx_status_date
ON PatchDeployments(Deployment_Status, Deployment_Date);
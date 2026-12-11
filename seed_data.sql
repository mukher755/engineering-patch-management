USE patch_management;

START TRANSACTION;

-- Sample engineering teams
INSERT INTO EngineeringTeams
    (Team_ID, Team_Name, Manager_Name, Team_Description)
VALUES
    (1, 'Desktop Services', 'Manager A',
        'Manages desktop infrastructure and endpoints'),
    (2, 'ServiceNow', 'Manager B',
        'Manages enterprise service management platforms'),
    (3, 'Cloud Engineering', 'Manager C',
        'Manages cloud infrastructure and platforms'),
    (4, 'Engineering Strategy', 'Manager D',
        'Supports engineering strategy and automation');

-- Sample systems
INSERT INTO Systems
    (System_ID, Team_ID, System_Name, VendorName)
VALUES
    (101, 1, 'Nutanix AOS', 'Nutanix'),
    (102, 3, 'GitHub Enterprise', 'GitHub'),
    (103, 1, 'Windows Server', 'Microsoft'),
    (104, 2, 'ServiceNow Platform', 'ServiceNow'),
    (105, 1, 'macOS', 'Apple'),
    (106, 3, 'Oracle Database', 'Oracle');

-- Sample patches
INSERT INTO Patches
    (Patch_ID, System_ID, Patch_Name, Severity)
VALUES
    (301, 101, 'Nutanix AOS Update', 'High'),
    (302, 102, 'GitHub Security Update', 'Critical'),
    (303, 103, 'Windows Security Update', 'Critical'),
    (304, 104, 'ServiceNow Platform Update', 'Medium'),
    (305, 105, 'macOS Security Update', 'High'),
    (306, 106, 'Oracle Database Update', 'Critical'),
    (307, 103, 'Windows Maintenance Update', 'Low'),
    (308, 102, 'GitHub Enterprise Update', 'Medium');

-- Sample patch deployments
INSERT INTO PatchDeployments
    (Deployment_ID, Patch_ID, Deployment_Status, Deployment_Date)
VALUES
    (401, 301, 'Pending', '2026-11-03'),
    (402, 302, 'Successful', '2026-11-01'),
    (403, 303, 'Pending', '2026-11-10'),
    (404, 304, 'Successful', '2026-11-12'),
    (405, 305, 'Failed', '2026-11-15'),
    (406, 306, 'Deferred', '2026-11-20'),
    (407, 307, 'Successful', '2026-12-01'),
    (408, 308, 'Pending', '2026-12-05');

COMMIT;
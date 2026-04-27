USE TNTL_TEST

CREATE TABLE WBSMaster
(
	WBS_Code			nvarchar(100),
	WBS_Desc			nvarchar(100),
	WBS_Year			decimal(18,2),
	BussFunc			nvarchar(100),
	Ori_CC_Code			decimal(18,2),
	Ori_CC_Name			nvarchar(100),
	Ori_BG_Amt			decimal(18,2),
	Status				nvarchar(100),
	Project				decimal(18,2),
	Product				decimal(18,2),
	ITTeam				nvarchar(100),
	ITAVP				nvarchar(100),
	Market				nvarchar(100)
)

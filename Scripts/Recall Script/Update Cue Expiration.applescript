--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EXP_MOVE_PLAYHEAD
set EXP_MOVE_PLAYHEAD to true
global EDIT_ONLY, TARGET_LIST_NAME
set TARGET_LIST_NAME to "Script Files"
set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()


utils's runRecall("Tools:Update Cue Expiration.scpt")

on loadQLabUtilities()
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.9.0")) then error "Utilities 1.9.0 required"
	return lib
end loadQLabUtilities

--------------------------------------------------------------------------------

--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.update-cue-expiration"
property SCRIPT_VERSION : "1.4.0"
property SCRIPT_DESCRIPTION : "Indexes cues marked EXP:: TRUE and their targets in the EXP.CONFIG Memo."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+, Update Cue Expiration.scpt"

--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
global TARGET_CUE_NUMBER, AUTO_START, PLAY_COUNT, FORCE_INFINITE_LOOP

--set TARGET_CUE_NUMBER to "AMB006"
--set AUTO_START to true
--set PLAY_COUNT to 1
--set FORCE_INFINITE_LOOP to false
--set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()

utils's runRecall("SFX Variations:Loop Cue.scpt")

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
-- Script metadata
--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.loop-cue"
property SCRIPT_VERSION : "1.2"
property SCRIPT_DESCRIPTION : "Repeats a target cue indefinitely or for a configured number of plays."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.9.0+, Loop Cue.scpt"

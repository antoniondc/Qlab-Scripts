-------------------------------------------------------------------------------
-- Trim Audio Silence
--------------------------------------------------------------------------------
global AUTO_THRESHOLD, TRIM_START_ENABLED, TRIM_END_ENABLED, START_PAD_MS, END_PAD_MS, START_THRESHOLD_DB, END_THRESHOLD_DB
--set AUTO_THRESHOLD to false
--set TRIM_START_ENABLED to false
--set TRIM_END_ENABLED to false
--set START_PAD_MS to 1
--set END_PAD_MS to 2000
-- Manual thresholds in dBFS when AUTO_THRESHOLD is false
--set START_THRESHOLD_DB to -40
--set END_THRESHOLD_DB to -45

-------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()
utils's runRecall("Cue:Inspector:Time & Loops:Trim Audio Silence.scpt")

on loadQLabUtilities()
	set rel to "Script Libraries:Qlab:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.16.0")) then error "Utilities 1.16.0 required"
	return lib
end loadQLabUtilities

--------------------------------------------------------------------------------
-- Script metadata
--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.trim-audio-silence"
property SCRIPT_VERSION : "1.9"
property SCRIPT_DESCRIPTION : "Trims selected audio cues with adaptive or manual thresholds."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Mic Pool (adapted by Antonio Nunes)"
property URL : "https://qlab.app/cookbook/top-and-tail/"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.16.0+, FFmpeg (QLab 5), Workspace cues DETECT and RMS (QLab 4), Trim Audio Silence.scpt"

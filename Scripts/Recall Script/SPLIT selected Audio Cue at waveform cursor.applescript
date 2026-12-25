--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
global EDIT_ONLY
set EDIT_ONLY to true -- Run only in Edit mode

set utils to my loadQLabUtilities()


utils's runRecall("Cue:Inspector:Time & Loops:SPLIT selected Audio Cue at waveform cursor.scpt")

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
property SCRIPT_ID : "qlab.recall.split-selected-audio-cue-at-waveform-cursor"
property SCRIPT_VERSION : "1.0"
property SCRIPT_DESCRIPTION : "Splits the selected audio cue at the waveform cursor."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Unknown"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4, 5"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (System Events), Accessibility"
property DEPENDENCIES : "Applescript Utilities.scpt 1.16.0+, SPLIT selected Audio Cue at waveform cursor.scpt"

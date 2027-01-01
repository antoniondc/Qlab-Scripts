--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "3.0.0"
property SCRIPT_DESCRIPTION : "Audio Convert entry point for Media Convert."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (System Events), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.16.0+, MediaTools.py, Python 3, afconvert, FFmpeg and FFprobe"

global TARGET_FORMAT, BIT_DEPTH, SAMPLE_RATE, PREFERRED_TOOL, MEDIA_MODE, MEDIA_POPUP, EDIT_ONLY
set mediaUtils to my loadQLabUtilities()
mediaUtils's runRecall("Cue:Inspector:Audio Level:Media Convert.scpt")

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.16.0")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab3:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.16.0")) then error "Utilities 1.16.0 required"
	return lib
end loadQLabUtilities

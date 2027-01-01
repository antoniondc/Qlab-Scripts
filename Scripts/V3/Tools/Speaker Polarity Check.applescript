--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "1.0.1"
property SCRIPT_DESCRIPTION : "Runs a speaker polarity check using test audio."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Ben Smith"
property URL : "https://bensmithsound.uk"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab)"
property DEPENDENCIES : "Applescript Utilities.scpt 1.11.0+, Polarity test audio, Polarity Checker"

-- @testedmacos 10.13.6
-- @testedqlab 4.6.9
-- @about Designed to work with the android app "Polarity Checker", with audio files stored in a hidden cue list. This script launches audio files.

-- @changelog
--   v1.0  + init


-- RUN SCRIPT -----------------------------

-- If there is no audio, check the routing of the audio files (in "Other Scripts")

global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(3, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

tell application id "com.figure53.QLab.3" to tell QS_WORKSPACE
	
	set playbackOptions to {"STOP", "Full Range", "80 Hz", "160 Hz", "500 Hz", "1k2 Hz", "4 kHz"}
	
	set polarityCheck to QS_LIBRARY's uiPolaritySample(playbackOptions)
	if polarityCheck is {"STOP"} then
		if cue "SPC" is running then
			stop cue "SPC"
			return
		else
			return
		end if
	end if
	
	QS_LIBRARY's uiInvertSignal()
	set invertCheck to button returned of result
	
	if polarityCheck is {"Full Range"} then set cueNum to "All"
	if polarityCheck is {"80 Hz"} then set cueNum to "80"
	if polarityCheck is {"160 Hz"} then set cueNum to "160"
	if polarityCheck is {"500 Hz"} then set cueNum to "500"
	if polarityCheck is {"1k2 Hz"} then set cueNum to "1k2"
	if polarityCheck is {"4 Khz"} then set cueNum to "4k"
	
	if invertCheck is "Yes" then set cuePrefix to "i"
	if invertCheck is "No" then set cuePrefix to "n"
	
	set fullCueNumber to cuePrefix & cueNum as string
	
	if cue "SPC" is running then
		if cue fullCueNumber is running then
			stop cue "SPC"
		else
			stop cue "SPC"
			delay 0.1
			start cue fullCueNumber
		end if
	else
		start cue fullCueNumber
	end if
	
	
end tell

on loadQLabUtilities()
	global QS_LINK_LIBRARY
	set linkedLib to missing value
	try
		set linkedLib to QS_LINK_LIBRARY
	end try
	if linkedLib is not missing value then
		linkedLib's requireLibraryVersion("1.13.0")
		return linkedLib
	end if
	set rel to "Script Libraries:Qlab3:Applescript Utilities.scpt"
	try
		set p to ((path to library folder from user domain as text) & rel) as alias
	on error
		set p to ((path to library folder from local domain as text) & rel) as alias
	end try
	set lib to load script p
	if not (lib's requireLibraryVersion("1.13.0")) then error "Utilities 1.13.0 required"
	return lib
end loadQLabUtilities

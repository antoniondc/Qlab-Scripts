-- QLab Scripts 1.9.3 | one dispatch per hotkey and action
set qsLib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
set qsEvent to qsLib's beginAction(5, true, false, "Inline: Nudge -10s")
if qsEvent is missing value then return
set qsDestination to item 3 of qsEvent
-- Only works properly when run as a separate process!
-- NB: the OSC command will NOT WORK if the workspace has a Passcode

set userNudge to -10

tell application id "com.figure53.QLab.5" to tell qsDestination
	repeat with eachCue in (selected as list)
		if q type of eachCue is not "Script" then -- Protect the script from running on itself
			try
				
				if running of eachCue is true then
					pause eachCue
					set startFlag to true
				else
					set startFlag to false
				end if
				
				(* -- AppleScript method, which inadvertently resets Audio Cues to their programmed levels
				set currentTime to action elapsed of eachCue
				load eachCue time currentTime + userNudge
				*)
				
				set currentTime to ((action elapsed of eachCue) - (pre wait of eachCue)) -- loadActionAt method adds pre wait back to time argument!
				set eachID to uniqueID of eachCue
				tell me to do shell script "echo '/workspace/" & (item 2 of qsEvent) & "/cue_id/" & eachID & "/loadActionAt " & currentTime + userNudge & "' | nc -u -w 0 localhost 53535"
				
				if startFlag is true then
					start eachCue
				end if
				
			end try
		end if
	end repeat
end tell
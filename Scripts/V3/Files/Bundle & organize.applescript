--------------------------------------------------------------------------------
-- 📄 Script metadata
--------------------------------------------------------------------------------
property SCRIPT_VERSION : "1.2.0"
property SCRIPT_DESCRIPTION : "Copies or moves workspace media into organized folders."
property SEPARATE_PROCESS : true
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "3"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (Finder), Read/write access to project files"
property DEPENDENCIES : "Applescript Utilities.scpt 1.16.0+, MediaTools.py, Python 3"

-- Previous macOS annotation: "10.14.6+"
-- Previous QLab annotation: "4.7+"

--------------------------------------------------------------------------------
-- ⚙️ Config
--------------------------------------------------------------------------------
-- Folder names (criadas apenas se o tipo existir)
property FOLDER_AUDIO : "audio"
property FOLDER_VIDEO : "video"
property FOLDER_MIDI : "midi"

-- Cue list names (criadas sob demanda; cor = green)
property CUE_LIST_AUDIO : "Audio Files"
property CUE_LIST_VIDEO : "Video Files"
property CUE_LIST_MIDI : "MIDI Files"

-- Cor para novas cue lists
property NEW_LIST_COLOR : "green"

-- Extensões por tipo (minúsculas, sem ponto)
property AUDIO_EXTS : {"wav", "aif", "aiff", "mp3", "m4a", "flac", "ogg"}
property VIDEO_EXTS : {"mov", "mp4", "m4v", "avi", "mkv", "prores", "dv"}
property MIDI_EXTS : {"mid", "midi"}

--------------------------------------------------------------------------------
-- 🧰 Entrypoint
--------------------------------------------------------------------------------
global EDIT_ONLY, QS_CONTEXT, QS_WORKSPACE, QS_LIBRARY
set modeUtils to my loadQLabUtilities()
set QS_LIBRARY to modeUtils
set QS_CONTEXT to modeUtils's beginExecution(3, true, false)
if QS_CONTEXT is missing value then return
set QS_WORKSPACE to item 3 of QS_CONTEXT

try
	runBundleAndOrganize()
on error errMsg number errNum
	if errNum is -128 then error number -128
	tell application "Script Editor"
		QS_LIBRARY's uiBundleError(errNum, errMsg)
	end tell
end try

on runBundleAndOrganize()
	-- 1) Base: pasta do show (pai do .cues)
	set {showRootPOSIX, ws} to my getShowRootAndWorkspace()
	
	-- 2) Descobrir tipos presentes na workspace
	set presentTypes to my scanWorkspaceMediaTypes(ws)
	
	-- 3) Criar pastas apenas para tipos encontrados
	set typeToFolder to my ensureFoldersForTypes(presentTypes, showRootPOSIX)
	
	-- 4) Indexar mapeamento arquivo->lista de cues que referenciam
	set fileMap to my buildFileTargetMap(ws)
	
	-- 5) Mover/Copiar conforme regras e atualizar targets
	my normalizeTargets(fileMap, typeToFolder, showRootPOSIX)
	
	-- 6) Importar arquivos “soltos” já nas pastas mas sem cue
	my importLooseFiles(ws, typeToFolder, fileMap)
	
	tell application "Script Editor"
		QS_LIBRARY's uiBundleComplete()
	end tell
end runBundleAndOrganize

--------------------------------------------------------------------------------
-- 🔎 Workspace & Paths
--------------------------------------------------------------------------------
on getShowRootAndWorkspace()
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT) to tell QS_WORKSPACE
		set ws to it
		set qlabDocPath to path of it
		end tell
	end using terms from
	set showRootPOSIX to QS_LIBRARY's mediaFolderRoot(qlabDocPath)
	return {showRootPOSIX, ws}
end getShowRootAndWorkspace

on hfsOrPosixToPOSIX(p)
	if (p as text) starts with "/" then
		return p as text
	else
		return POSIX path of p
	end if
end hfsOrPosixToPOSIX

on joinText(theList, delim)
	set AppleScript's text item delimiters to delim
	set out to theList as text
	set AppleScript's text item delimiters to ""
	return out
end joinText

--------------------------------------------------------------------------------
-- 📊 Tipos presentes na workspace
--------------------------------------------------------------------------------
on scanWorkspaceMediaTypes(ws)
	set foundAudio to false
	set foundVideo to false
	set foundMIDI to false
	
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT) to tell ws
		set allCues to cues
		repeat with c in allCues
			try
				set qt to q type of c
				if qt is "Audio" then
					set foundAudio to true
				else if qt is "Video" then
					set foundVideo to true
				else if qt is "MIDI File" then
					set foundMIDI to true
				end if
			end try
		end repeat
		end tell
	end using terms from
	
	set out to {}
	if foundAudio then set end of out to "audio"
	if foundVideo then set end of out to "video"
	if foundMIDI then set end of out to "midi"
	return out
end scanWorkspaceMediaTypes

--------------------------------------------------------------------------------
-- 📁 Criar pastas apenas se o tipo existir
--------------------------------------------------------------------------------
on ensureFoldersForTypes(typeList, showRootPOSIX)
	script map
		property audio : missing value
		property video : missing value
		property midi : missing value
	end script
	
	repeat with t in typeList
		set tt to t as text
		if tt = "audio" then
			set map's audio to my ensureFolder(showRootPOSIX, FOLDER_AUDIO)
		else if tt = "video" then
			set map's video to my ensureFolder(showRootPOSIX, FOLDER_VIDEO)
		else if tt = "midi" then
			set map's midi to my ensureFolder(showRootPOSIX, FOLDER_MIDI)
		end if
	end repeat
	
	return map
end ensureFoldersForTypes

on ensureFolder(basePOSIX, subName)
	set targetPOSIX to basePOSIX & "/" & subName
	do shell script "/bin/mkdir -p " & quoted form of targetPOSIX
	return targetPOSIX
end ensureFolder

--------------------------------------------------------------------------------
-- 🗺️ Arquivo -> {cues...}
--------------------------------------------------------------------------------
on buildFileTargetMap(ws)
	script tbl
		property kv : {}
	end script
	
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT) to tell ws
		set allCues to cues
		repeat with c in allCues
			try
				set f to file target of c
				if f is not missing value then
					set fp to my hfsOrPosixToPOSIX(f as text)
					my tablePush(tbl, fp, c)
				end if
			end try
		end repeat
		end tell
	end using terms from
	return tbl
end buildFileTargetMap

on tablePush(tbl, key, cueRef)
	set theList to tbl's kv
	set found to false
	repeat with i from 1 to (count of theList)
		set row to item i of theList
		if item 1 of row = key then
			set end of (item 2 of row) to cueRef
			set found to true
			exit repeat
		end if
	end repeat
	if not found then
		set end of tbl's kv to {key, {cueRef}}
	end if
end tablePush

on tableKeys(tbl)
	set ks to {}
	repeat with row in tbl's kv
		set end of ks to item 1 of row
	end repeat
	return ks
end tableKeys

on tableGet(tbl, key)
	repeat with row in tbl's kv
		if item 1 of row = key then return item 2 of row
	end repeat
	return {}
end tableGet

--------------------------------------------------------------------------------
-- 🔁 Normalizar targets (mover/copiar + atualizar paths)
--------------------------------------------------------------------------------
on normalizeTargets(fileMap, typeToFolder, showRootPOSIX)
	set keys to my tableKeys(fileMap)
	repeat with k in keys
		set srcPOSIX to k as text
		set ext to my fileExtension(srcPOSIX)
		set mType to my guessMediaTypeFromExt(ext)
		
		if mType is missing value then
			-- sem tipo reconhecido: ignora
		else
			-- pasta correta para o tipo
			set destDir to my folderForType(typeToFolder, mType)
			if destDir is missing value then
				-- tipo não listado em presentTypes: cria on-demand
				if mType = "audio" then
					set destDir to my ensureFolder(showRootPOSIX, FOLDER_AUDIO)
				else if mType = "video" then
					set destDir to my ensureFolder(showRootPOSIX, FOLDER_VIDEO)
				else if mType = "midi" then
					set destDir to my ensureFolder(showRootPOSIX, FOLDER_MIDI)
				end if
			end if
			
			set isInsideShow to my pathIsInside(srcPOSIX, showRootPOSIX)
			if not my pathIsInside(srcPOSIX, destDir) then
				set destPOSIX to QS_LIBRARY's mediaOperation({"copy", srcPOSIX, destDir})
				my updateAllCueTargets(fileMap, srcPOSIX, destPOSIX)
				if isInsideShow and srcPOSIX is not destPOSIX and (count (my tableGet(fileMap, destPOSIX))) > 0 then
					-- Only retire a verified copy after all references were updated.
					do shell script "/usr/bin/cmp -s " & quoted form of srcPOSIX & " " & quoted form of destPOSIX
					tell application "Finder" to delete (POSIX file srcPOSIX as alias)
				end if
			end if
		end if
	end repeat
end normalizeTargets

on folderForType(typeToFolder, mType)
	if mType = "audio" then return typeToFolder's audio
	if mType = "video" then return typeToFolder's video
	if mType = "midi" then return typeToFolder's midi
	return missing value
end folderForType

on fileExtension(p)
	set AppleScript's text item delimiters to "."
	set parts to text items of p
	if (count of parts) < 2 then return ""
	set ext to item -1 of parts
	return my lowerText(ext)
end fileExtension

on fileName(p)
	set AppleScript's text item delimiters to "/"
	set parts to text items of p
	return item -1 of parts
end fileName

on lowerText(t)
	try
		return do shell script "/usr/bin/tr '[:upper:]' '[:lower:]'<<<" & quoted form of t
	on error
		return t
	end try
end lowerText

on guessMediaTypeFromExt(ext)
	set e to my lowerText(ext)
	if e is "" then return missing value
	if e is in AUDIO_EXTS then return "audio"
	if e is in VIDEO_EXTS then return "video"
	if e is in MIDI_EXTS then return "midi"
	return missing value
end guessMediaTypeFromExt

on pathIsInside(p, base)
	set pp to p as text
	set bb to base as text
	if pp starts with (bb & "/") then return true
	if pp = bb then return true
	return false
end pathIsInside

on pathIsInsideAny(p, baseList)
	repeat with b in baseList
		if b is not missing value then
			if my pathIsInside(p, b as text) then return true
		end if
	end repeat
	return false
end pathIsInsideAny

on fileExists(p)
	try
		do shell script "/bin/test -f " & quoted form of p
		return true
	on error
		return false
	end try
end fileExists



on parentDir(p)
	set AppleScript's text item delimiters to "/"
	set parts to text items of p
	if (count of parts) ≤ 1 then return "/"
	return "/" & my joinText(items 1 thru -2 of parts, "/")
end parentDir

on makeCueInList(listRef, cueType, filePOSIXPath)
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT)
		-- 1) criar o cue no container correto (a cue list)
		if cueType is "Audio" then
			tell listRef to set newCue to make type "Audio"
		else if cueType is "Video" then
			tell listRef to set newCue to make type "Video"
		else if cueType is "MIDI File" then
			tell listRef to set newCue to make type "MIDI File"
		else
			error "Unsupported cue type: " & cueType number -10000
		end if
		
		-- 2) setar o target (se fornecido)
		if filePOSIXPath is not missing value and filePOSIXPath is not "" then
			set file target of newCue to POSIX file filePOSIXPath
			try
				set q name of newCue to my fileName(filePOSIXPath)
			end try
		end if
		
		-- 3) garantir que foi parar no final da lista (estético/consistente)
		try
			move newCue to end of cues of listRef
		end try
		return newCue
		end tell
	end using terms from
end makeCueInList

on updateAllCueTargets(fileMap, oldPOSIX, newPOSIX)
	set cuesUsing to my tableGet(fileMap, oldPOSIX)
	if (count of cuesUsing) = 0 then return
	
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT)
		repeat with c in cuesUsing
			set file target of c to POSIX file newPOSIX
			if (POSIX path of (file target of c as alias)) is not newPOSIX then error "Target update failed."
		end repeat
		end tell
	end using terms from
	
	-- rebuild simples trocando a chave antiga pela nova
	script rebuilt
		property kv : {}
	end script
	repeat with row in fileMap's kv
		set k to item 1 of row
		set v to item 2 of row
		if k = oldPOSIX then
			set end of rebuilt's kv to {newPOSIX, v}
		else
			set end of rebuilt's kv to row
		end if
	end repeat
	set fileMap's kv to rebuilt's kv
end updateAllCueTargets

--------------------------------------------------------------------------------
-- ➕ Importar arquivos que estão na pasta mas não têm cue
--------------------------------------------------------------------------------
on importLooseFiles(ws, typeToFolder, fileMap)
	set knownFiles to my tableKeys(fileMap)
	set knownSet to my listToSet(knownFiles)
	
	-- AUDIO
	if typeToFolder's audio is not missing value then
		set audioList to my listFiles(typeToFolder's audio)
		set audioListRef to my findOrCreateCueList(ws, my cueListNameForType("audio"), NEW_LIST_COLOR)
		repeat with f in audioList
			set fp to f as text
			if not my setHas(knownSet, fp) then
				set ext to my fileExtension(fp)
				if (my guessMediaTypeFromExt(ext)) = "audio" then
					my makeCueInList(audioListRef, "audio", fp)
				end if
			end if
		end repeat
	end if
	
	-- VIDEO
	if typeToFolder's video is not missing value then
		set videoList to my listFiles(typeToFolder's video)
		set videoListRef to my findOrCreateCueList(ws, my cueListNameForType("video"), NEW_LIST_COLOR)
		repeat with f in videoList
			set fp to f as text
			if not my setHas(knownSet, fp) then
				set ext to my fileExtension(fp)
				if (my guessMediaTypeFromExt(ext)) = "video" then
					my makeCueInList(videoListRef, "video", fp)
				end if
			end if
		end repeat
	end if
	
	-- MIDI
	if typeToFolder's midi is not missing value then
		set midiList to my listFiles(typeToFolder's midi)
		set midiListRef to my findOrCreateCueList(ws, my cueListNameForType("midi"), NEW_LIST_COLOR)
		repeat with f in midiList
			set fp to f as text
			if not my setHas(knownSet, fp) then
				set ext to my fileExtension(fp)
				if (my guessMediaTypeFromExt(ext)) = "midi" then
					my makeCueInList(midiListRef, "midi", fp)
				end if
			end if
		end repeat
	end if
end importLooseFiles


on listFiles(dirPOSIX)
	try
		set txt to do shell script "/usr/bin/find " & quoted form of dirPOSIX & " -type f -maxdepth 1 2>/dev/null"
		if txt = "" then return {}
		set AppleScript's text item delimiters to linefeed
		return text items of txt
	on error
		return {}
	end try
end listFiles

on listToSet(lst)
	script s
		property kv : {}
	end script
	repeat with k in lst
		set end of s's kv to (k as text)
	end repeat
	return s
end listToSet

on setHas(s, key)
	repeat with k in s's kv
		if (k as text) = (key as text) then return true
	end repeat
	return false
end setHas

on importListIfMissing(ws, fileList, knownSet, mType)
	repeat with f in fileList
		set fp to f as text
		if not my setHas(knownSet, fp) then
			set ext to my fileExtension(fp)
			set gType to my guessMediaTypeFromExt(ext)
			if gType = mType then
				my makeCueForFile(ws, fp, mType)
			end if
		end if
	end repeat
end importListIfMissing

--------------------------------------------------------------------------------
-- ✅ Handlers seguros para criar cue e cue list
--------------------------------------------------------------------------------
on makeCueForFile(ws, filePOSIX, mType)
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT) to tell ws
		set listRef to my findOrCreateCueList(ws, my cueListNameForType(mType), NEW_LIST_COLOR)
		
		if mType = "audio" then
			tell listRef to set newCue to make type "Audio"
		else if mType = "video" then
			tell listRef to set newCue to make type "Video"
		else if mType = "midi" then
			tell listRef to set newCue to make type "MIDI File"
		else
			return
		end if
		
		set file target of newCue to POSIX file filePOSIX
		try
			set q name of newCue to my fileName(filePOSIX)
		end try
		
		-- opcional: garantir que vá ao final visualmente
		try
			using terms from application id "com.figure53.QLab.3"
				tell application id (item 1 of QS_CONTEXT) to move newCue to end of cues of listRef
			end using terms from
		end try
		end tell
	end using terms from
end makeCueForFile

on cueListNameForType(mType)
	if mType = "audio" then return CUE_LIST_AUDIO
	if mType = "video" then return CUE_LIST_VIDEO
	if mType = "midi" then return CUE_LIST_MIDI
	return "Files"
end cueListNameForType

on findOrCreateCueList(ws, listName, colorName)
	using terms from application id "com.figure53.QLab.3"
		tell application id (item 1 of QS_CONTEXT)
		-- tentar achar pelo nome
		try
			return (first cue list of ws whose q name is listName)
		end try
		
		-- criar quando não existe
		tell ws to set newList to make type "cue list"
		set q name of newList to listName
		try
			-- QLab 3 has no cue color property.
		end try
		
		-- opcional: empurrar pro fim
		try
			move newList to end of cues of ws
		end try
		return newList
		end tell
	end using terms from
end findOrCreateCueList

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

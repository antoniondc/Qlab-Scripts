"""Inspect macOS bundle metadata and Mach-O deployment targets on Linux."""
import plistlib
import struct
import zipfile

ARCH = {0x01000007: "x86_64", 0x0100000C: "arm64"}
ROOTS = {"manager": "QLab Advanced Scripts Manager.app",
         "exchange": "QLab Exchange.app", "remote": "Tools/QLabRemote/QLab Remote.app"}
BINARIES = {
    "manager": ["MacOS/applet", "Resources/Native/ShowCuePicker",
                "Resources/Native/midi", "Resources/Native/marker-send"],
    "exchange": ["MacOS/Exchange", "MacOS/ExchangeUI"],
    "remote": ["MacOS/Remote", "Helpers/Waveform"],
}
RESOURCES = {
    "manager": ["ManagerBackend.sh", "Runtime.sh", "Github.sh", "Scripts/main.scpt"],
    "exchange": ["engine.sh", "bridge.py", "exchange.py", "convert.py", "4.7.qlab4",
                 "5.6.5.qlab5", "runtime/3.11/bin/python3.11", "runtime/3.7/bin/python3.7"],
    "remote": [],
}


def targets(raw):
    """Return each 64-bit Mach-O slice's minimum macOS version."""
    if raw[:4] == bytes.fromhex("cafebabe"):
        count = struct.unpack_from(">I", raw, 4)[0]
        if not 1 <= count <= 16:
            raise ValueError("Invalid universal binary")
        result = {}
        for i in range(count):
            cpu, _, start, size, _ = struct.unpack_from(">5I", raw, 8 + 20*i)
            if cpu not in ARCH:
                continue
            if start < 8 + count*20 or start + size > len(raw):
                raise ValueError("Invalid slice")
            result[ARCH[cpu]] = thin(raw[start:start+size], cpu)
        return result
    cpu = struct.unpack_from("<I", raw, 4)[0]
    return {ARCH[cpu]: thin(raw, cpu)}


def thin(raw, cpu):
    magic, actual, _, _, count, length = struct.unpack_from("<6I", raw)
    if magic != 0xfeedfacf or cpu != actual or length + 32 > len(raw):
        raise ValueError("Invalid Mach-O header")
    pos = 32
    for _ in range(count):
        cmd, size = struct.unpack_from("<II", raw, pos)
        if size < 8 or pos + size > length + 32:
            raise ValueError("Invalid load command")
        if cmd in (0x24, 0x32) and size >= 16:
            platform, version = struct.unpack_from("<II", raw, pos + 8)
            if cmd == 0x24:
                version = platform
            elif platform != 1:
                raise ValueError("Expected macOS")
            return f"{version >> 16}.{version >> 8 & 255}.{version & 255}"
        pos += size
    raise ValueError("Missing deployment target")


def inspect(key, path, remote_arch="x86_64"):
    with zipfile.ZipFile(path) as z:
        if key == "logger":
            for required in ("Instalar.command", "Web/report.html"):
                if not z.getinfo("Tools/QLabLogger/" + required).file_size:
                    raise ValueError(required)
            return {"type": "installer"}
        root = ROOTS[key] + "/Contents/"
        info = plistlib.loads(z.read(root + "Info.plist"))
        if "MacOS/" + info["CFBundleExecutable"] != BINARIES[key][0]:
            raise ValueError("Unexpected launcher")
        for resource in RESOURCES[key]:
            if not z.getinfo(root + "Resources/" + resource).file_size:
                raise ValueError(resource)
        binaries = {}
        for name in BINARIES[key]:
            entry = z.getinfo(root + name)
            if not (entry.external_attr >> 16) & 0o111:
                raise ValueError(f"Not executable: {name}")
            arches = targets(z.read(entry))
            required = {remote_arch} if key == "remote" else set(ARCH.values())
            if not required.issubset(arches):
                raise ValueError(f"Missing architecture in {name}: {required - arches.keys()}")
            # Launcher and optional UI have distinct deployment targets.
            limit = None
            if key == "remote" or name == "MacOS/ExchangeUI":
                limit = (13, 0, 0)
            elif name.startswith("Resources/Native/"):
                limit = (12, 0, 0)
            if limit and any(tuple(map(int, v.split("."))) > limit for v in arches.values()):
                raise ValueError(f"Deployment target increased for {name}: {arches}")
            binaries[name] = arches
        return {"version": info.get("CFBundleShortVersionString"),
                "minimum_macos": info.get("LSMinimumSystemVersion"),
                "deployment_targets": binaries}

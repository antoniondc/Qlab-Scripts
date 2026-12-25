"""QLab Bundle Manager. Executar pelo .command no macOS."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
FOLDERS = ('Audio', 'Video', 'MIDI')
BIN = 'Unused Media'
MEDIA = set('wav wave aif aiff aifc caf m4a mp3 flac ogg opus ac3 aac mov mp4 m4v avi mkv dv mpg mpeg webm png jpg jpeg tif tiff heic gif bmp pdf mid midi'.split())


def osa(*args):
    result = subprocess.run(['/usr/bin/osascript', *map(str, args)], text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or 'AppleScript interrompido')
    return result.stdout.rstrip('\n')


def bridge(action, version, *args):
    return osa(HERE / 'Manager.scpt', action, version, *args)


def choose(title, items):
    print('\n' + title)
    for i, label in enumerate(items, 1):
        print(f'  {i}. {label}')
    n = int(input('Número (Enter cancela) › ') or 0)
    if not 1 <= n <= len(items):
        raise KeyboardInterrupt
    return items[n-1]


def select(items):
    if not items:
        return []
    for i, p in enumerate(items, 1):
        print(i, str(p))
    s = input('Escolha números separados por espaço ou * para todos (Enter cancela) › ')
    if s.strip() == '*':
        return items
    ids = sorted(set(map(int, s.split())))
    if any(i < 1 or i > len(items) for i in ids):
        raise ValueError('Seleção inválida')
    return [items[i-1] for i in ids]


def walk(folder):
    if folder.is_symlink():
        raise ValueError(f'Pasta simbólica ignorada por segurança — {folder}')
    if folder.exists():
        for p in folder.iterdir():
            if p.name.startswith('.') or p.name == 'Icon\r' or p.is_symlink():
                continue
            if p.is_dir():
                yield from walk(p)
            elif p.is_file():
                yield p


def inventory(root):
    result = {}
    for name in FOLDERS:
        for p in walk(root / name):
            if p.suffix.lower()[1:] in MEDIA:
                s = p.stat()
                result[p.relative_to(root)] = (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
    return result


def documents(doc, scope):
    yield doc
    if scope:
        for p in doc.parent.iterdir():
            if p.suffix.lower() in ('.qlab4', '.qlab5') and not p.samefile(doc):
                yield p
    if scope == 2:
        for p in walk(doc.parent / 'Backups'):
            if '.qlab' in p.name.lower():
                yield p


def scan(doc, scope, read=bridge):
    protected, missing, blocked = set(), [], []
    for path in documents(doc, scope):
        try:
            if path.suffix.lower() not in ('.qlab4', '.qlab5'):
                raise ValueError('Formato desconhecido')
            version = path.suffix[-1]
            if path != doc and osa('-e', f'application id "com.figure53.QLab.{version}" is running') != 'true':
                raise ValueError('QLab fechado')
            rows = json.loads(read('scan', version, path))
            for uid, kind, label, target in rows:
                if not target or not Path(target).is_file():
                    missing.append((path, uid, label, target))
                else:
                    s = Path(target).stat()
                    protected.add((s.st_dev, s.st_ino))
        except Exception as err:
            blocked.append(f'{path} — {err}')
    files = inventory(doc.parent)
    unused = sorted(p for p, info in files.items() if info[:2] not in protected)
    return files, unused, missing, blocked


def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()


def duplicates(root, files):
    sizes, matches = {}, {}
    for p, info in files.items():
        sizes.setdefault(info[2], []).append(p)
    for group in sizes.values():
        if len(group) > 1:
            for p in group:
                matches.setdefault(digest(root/p), []).append(p)
    return [v for v in matches.values() if len(v) > 1]


def safe_path(root, rel):
    if rel.is_absolute() or '..' in rel.parts or len(rel.parts) < 2 or rel.parts[0] not in FOLDERS:
        raise ValueError('Caminho inválido')
    p = root
    for part in rel.parts:
        p = p/part
        if p.is_symlink():
            raise ValueError(f'Link simbólico — {p}')
    return p


def transfer(src, dst):
    if not stat.S_ISREG(src.lstat().st_mode):
        raise ValueError('Origem inválida')
    dst.parent.mkdir(parents=True, exist_ok=True)
    # Mesmo volume. O link falha se o destino existir. Interrupção conserva os dados.
    os.link(src, dst, follow_symlinks=False)
    if not src.samefile(dst):
        raise RuntimeError('Falha ao conferir o destino')
    src.unlink()


def quarantine(root, selected, files, report):
    base = root/BIN
    if base.is_symlink():
        raise ValueError('Quarentena simbólica')
    batch = base/datetime.datetime.now().strftime('%Y-%m-%d %H-%M-%S-%f')
    batch.mkdir(parents=True)
    print('Quarentena em', batch)
    (batch/'Clean Report.txt').write_text(report)
    with (batch/'manifest.jsonl').open('x') as journal:
        for rel in selected:
            src = safe_path(root, rel)
            checksum = digest(src)
            s = src.stat()
            if files[rel] != (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns):
                raise RuntimeError(f'Arquivo alterado — {rel}')
            journal.write(json.dumps([str(rel), checksum]) + '\n')
            journal.flush()
            os.fsync(journal.fileno())
            transfer(src, safe_path(batch, rel))
    return batch


def restore(root, batch):
    if batch.parent != root/BIN or batch.parent.is_symlink() or batch.is_symlink():
        raise ValueError('Quarentena inválida')
    count = 0
    for line in (batch/'manifest.jsonl').read_text().splitlines():
        name, checksum = json.loads(line)
        rel = Path(name)
        src, dst = safe_path(batch, rel), safe_path(root, rel)
        if not src.exists():
            continue
        if dst.exists() or digest(src) != checksum:
            print('Conflito, mantido na quarentena —', rel)
            continue
        transfer(src, dst)
        count += 1
    return count


def main():
    op = choose('Bundle Manager', ['Bundle & Copy / Move', 'Clean Bundle', 'Restore Clean Bundle',
        'Find Duplicates', 'Find Missing Files', 'Import Unused Media', 'Apply Folder Icons'])
    if op.startswith('Bundle'):
        return subprocess.run(['/usr/bin/osascript', HERE/'Bundle.scpt'], check=True)
    if op.startswith('Restore'):
        base = Path(osa('-e', 'POSIX path of (choose folder with prompt "Escolha a pasta do espetáculo")'))/BIN
        batches = sorted((p for p in base.iterdir() if (p/'manifest.jsonl').is_file()), reverse=True)
        if not batches:
            return print('Nenhum lote encontrado.')
        batch = choose('Restaurar lote sem sobrescrever arquivos', batches)
        return print('Arquivos restaurados', restore(base.parent, batch))
    version = choose('Versão da workspace ativa', ['5', '4'])
    doc = Path(bridge('front', version))
    if not doc.is_absolute() or not doc.is_file() or doc.suffix.lower() != '.qlab'+version:
        raise ValueError('Salve a workspace primeiro.')
    root = doc.parent
    print(doc)
    if op.startswith('Apply'):
        for f in ('Audio', 'Video', 'Backups'):
            print(f, osa('-e', 'on run argv\nset b to load script (POSIX file (item 1 of argv))\nreturn b\'s prepareFolder(item 2 of argv, item 3 of argv)\nend run', HERE/'Bundle.scpt', root/f, f))
        return
    if op == 'Find Duplicates':
        groups = duplicates(root, inventory(root))
        print('Grupos idênticos', len(groups))
        for group in groups:
            print(' • '.join(map(str, group)))
        return
    scopes = ['Somente atual', 'Todas na pasta', 'Todas na pasta e Backups']
    scope = 0 if op == 'Find Missing Files' else scopes.index(choose('Escopo (abra as versões a proteger no QLab)', scopes))
    files, unused, missing, blocked = scan(doc, scope)
    lines = [str(doc), scopes[scope], f'{len(files)} mídias nas pastas • {len(unused)} sem referência confirmada • {len(missing)} vínculos ausentes',
             f'{sum(files[p][2] for p in unused)/1e6:.2f} MB candidatos. Quarentena não libera espaço.']
    lines += ['Não analisada — '+b for b in blocked]
    lines += [f'Ausente — {p.name} • {nm} • {t}' for p, uid, nm, t in missing]
    lines += [f'{"Revisar" if p in unused else "Em uso"} — {p}' for p in sorted(files)]
    report = '\n'.join(lines)
    print(report)
    with tempfile.NamedTemporaryFile(mode='w', prefix='Clean-', suffix='.txt', delete=False) as out:
        out.write(report)
        print('Relatório', out.name)
    if op == 'Find Missing Files':
        for _, uid, nm, old in missing:
            if input(f'Revincular {nm} ({old})? [s/N] ').lower() == 's':
                new = osa('-e', 'POSIX path of (choose file with prompt "Escolha a mídia correta")')
                bridge('repair', version, doc, new, uid, old)
        return print('Confira as cues e salve se houver alterações.')
    if blocked or missing:
        return print('Operação bloqueada. Abra as versões indicadas e resolva os vínculos ausentes.')
    if not unused:
        return print('Nenhuma mídia sem uso.')
    selected = select(unused)
    if not selected:
        return
    if op.startswith('Import'):
        if input('Criar cues na lista ativa? Digite IMPORTAR › ') != 'IMPORTAR':
            return
        for p in selected:
            bridge('import', version, doc, root/p, 'MIDI File' if p.parts[0]=='MIDI' else p.parts[0])
        return print('Confira e salve a workspace.')
    print(f'{len(selected)} arquivo(s). Escopo — {scopes[scope]}. Projetos fora do escopo podem perder vínculos.')
    if input('Digite QUARENTENA para mover › ') != 'QUARENTENA':
        return
    if bridge('front', version) != str(doc) or scan(doc, scope) != (files, unused, missing, blocked):
        raise RuntimeError('A análise mudou. Revise novamente.')
    quarantine(root, selected, files, report)
    print('Concluído. Use Restore Clean Bundle para desfazer.')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('Interrompido.')
    except Exception as exc:
        print('Operação interrompida —', exc, '\nConfira eventuais alterações parciais.')
        raise SystemExit(1)

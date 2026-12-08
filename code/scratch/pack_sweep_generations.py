"""Package archived generation files with portable, reproducible tar metadata."""
import hashlib
import io
import tarfile


def pack_generations(source, output):
    """Pack the JSONL tree at source into output and return member-name to SHA-256."""
    hashes = {}
    with tarfile.open(output, 'w:xz', format=tarfile.USTAR_FORMAT) as archive:
        for path in [source, *sorted(source.rglob('*'), key=lambda item: item.as_posix())]:
            name = ('generations' / path.relative_to(source)).as_posix()
            info = tarfile.TarInfo(name)
            if path.is_symlink():
                raise ValueError(f'Unexpected symbolic link: {path}')
            if path.is_dir():
                info.type = tarfile.DIRTYPE
                info.mode = 0o755
                archive.addfile(info)
            elif path.is_file() and path.suffix == '.jsonl':
                data = path.read_bytes()
                hashes[name] = hashlib.sha256(data).hexdigest()
                info.size = len(data)
                info.mode = 0o644
                archive.addfile(info, io.BytesIO(data))
            else:
                raise ValueError(f'Unexpected generation member: {path}')
    return hashes

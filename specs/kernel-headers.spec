Name:           kernel-headers
Version:        7.4
Release:        1
AutoReqProv:    no
Summary:        User-space API headers for Linux 7.4
License:        GPL-2.0 WITH Linux-syscall-note
URL:            https://www.kernel.org/
Source0:        https://cdn.kernel.org/pub/linux/kernel/v7.x/linux-7.4.tar.xz
BuildRequires:  cc

%description
Sanitised Linux kernel UAPI headers as installed by
`make headers_install` (x86_64).  Provides the /usr/include/linux, asm,
asm-generic, drm, misc, mtd, rdma, sound, video, xen, cxl, fwctl and
regulator headers used by C libraries and applications.

%prep
%setup -n linux-7.4

%build
# The kernel's headers step runs host helpers (scripts/basic/fixdep,
# scripts/unifdef, ...) compiled with HOSTCC, which defaults to gcc; the
# chroot is musl-only so point it at the musl cc wrapper.
make ARCH=x86_64 HOSTCC=%{__cc} CC=%{__cc} headers

%install
rm -rf %{buildroot}/usr/include
mkdir -p %{buildroot}/usr/include
# The final INSTALL step of `make headers_install` uses rsync, which the
# chroot does not have: replicate its `rsync -mrl --include='*/'
# --include='*.h' --exclude='*' usr/include ...` with find + cp and drop
# the per-file make .cmd stamp files.
(cd usr/include && find . -name '*.h' -o -type d) | while IFS= read -r p; do
  if [ -d "usr/include/$p" ]; then
    mkdir -p "%{buildroot}/usr/include/$p"
  else
    cp -p "usr/include/$p" "%{buildroot}/usr/include/$p"
  fi
done

%files
/usr/include/asm
/usr/include/asm-generic
/usr/include/cxl
/usr/include/drm
/usr/include/fwctl
/usr/include/linux
/usr/include/misc
/usr/include/mtd
/usr/include/rdma
/usr/include/regulator
/usr/include/scsi
/usr/include/sound
/usr/include/video
/usr/include/xen

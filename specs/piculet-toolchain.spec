Name:           piculet-toolchain
Version:        0.1
Release:        1
AutoReqProv:    no
Summary:        Piculet compiler wrappers and base system configuration
License:        BlueOak-1.0.0
URL:            https://piculet.example/
BuildRequires:  cc

%description
piculet-toolchain provides the cc/c++ compiler wrapper scripts that invoke
clang with the Piculet target triple, sysroot and runtime library settings,
together with the base /etc/passwd, /etc/group and the RPM macros used to
build Piculet packages.

%build
# nothing to compile

%install
mkdir -p %{buildroot}/usr/bin %{buildroot}/etc/rpm
cat > %{buildroot}/usr/bin/cc <<'EOF'
#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
compile=0
for a in "$@"; do case "$a" in -c|-E|-S) compile=1 ;; esac; done
if [ "$compile" = 1 ]; then
  exec "$here/clang" --target=x86_64-linux-musl --sysroot="$here/../.." "$@"
else
  exec "$here/clang" --target=x86_64-linux-musl --sysroot="$here/../.." -rtlib=compiler-rt -fuse-ld=lld "$@"
fi
EOF
cat > %{buildroot}/usr/bin/c++ <<'EOF'
#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
compile=0
for a in "$@"; do case "$a" in -c|-E|-S) compile=1 ;; esac; done
if [ "$compile" = 1 ]; then
  exec "$here/clang++" --target=x86_64-linux-musl --sysroot="$here/../.." -stdlib=libc++ "$@"
else
  exec "$here/clang++" --target=x86_64-linux-musl --sysroot="$here/../.." -rtlib=compiler-rt -fuse-ld=lld -stdlib=libc++ "$@" -lc++ -lc++abi -lunwind
fi
EOF
chmod 0755 %{buildroot}/usr/bin/cc %{buildroot}/usr/bin/c++
cat > %{buildroot}/etc/passwd <<'EOF'
root:x:0:0:root:/root:/bin/sh
nobody:x:65534:65534:nobody:/:/bin/false
EOF
cat > %{buildroot}/etc/group <<'EOF'
root:x:0:
nobody:x:65534:
EOF
cat > %{buildroot}/etc/rpm/macros.piculet <<'EOF'
# piculet rpm macros (stage 3+)
%_lib lib
%_enable_debug_packages 0
%__os_install_post %{nil}
%__arch_install_post %{nil}
EOF
chmod 0644 %{buildroot}/etc/passwd %{buildroot}/etc/group %{buildroot}/etc/rpm/macros.piculet

%files
/etc/group
/etc/passwd
/etc/rpm/macros.piculet
/usr/bin/c++
/usr/bin/cc

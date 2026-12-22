Name:           llvm
Version:        23.1.8
Release:        1
AutoReqProv:    no
Summary:        LLVM/Clang compiler toolchain with LLD
License:        Apache-2.0 WITH LLVM-exception
URL:            https://llvm.org/
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-23.1.8/llvm-project-23.1.8.src.tar.xz
BuildRequires:  cc cmake ninja

%description
LLVM is a compiler infrastructure project: a set of reusable libraries and
tools providing an SSA-based, type-safe, low-level virtual machine and a
retargetable optimizing compiler.  This package provides Clang, LLD and the
selected LLVM toolchain tools (ar, ranlib, lib, nm, objcopy, strip, config)
configured for the x86_64 Linux musl target, plus the LLVM C/C++ headers.

%prep
%setup -n llvm-project-23.1.8.src

%build
JOBS=$(echo %{?_smp_mflags} | sed 's/^-j//')
[ -n "$JOBS" ] || JOBS=2
cmake -G Ninja -S llvm -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_C_COMPILER=%{__cc} \
  -DCMAKE_CXX_COMPILER=%{__cxx} \
  -DCMAKE_C_FLAGS="%{optflags}" \
  -DCMAKE_CXX_FLAGS="%{optflags}" \
  -DLLVM_TARGETS_TO_BUILD=X86 \
  -DLLVM_ENABLE_PROJECTS='clang;lld' \
  -DLLVM_ENABLE_ASSERTIONS=OFF \
  -DLLVM_INCLUDE_TESTS=OFF -DLLVM_INCLUDE_BENCHMARKS=OFF \
  -DLLVM_INCLUDE_EXAMPLES=OFF -DLLVM_INCLUDE_DOCS=OFF \
  -DLLVM_ENABLE_PLUGINS=OFF -DLLVM_ENABLE_TERMINFO=OFF \
  -DLLVM_ENABLE_FFI=OFF -DLLVM_ENABLE_ZLIB=OFF -DLLVM_ENABLE_ZSTD=OFF \
  -DLLVM_ENABLE_BINDINGS=OFF -DLLVM_INCLUDE_UTILS=OFF \
  -DCLANG_INCLUDE_DOCS=OFF -DCLANG_ENABLE_STATIC_ANALYZER=OFF -DCLANG_ENABLE_ARCMT=OFF \
  -DLLVM_USE_LINKER=lld \
  -DLLVM_PARALLEL_COMPILE_JOBS="$JOBS" -DLLVM_PARALLEL_LINK_JOBS=1 \
  -DLLVM_DISTRIBUTION_COMPONENTS="clang;clang-resource-headers;lld;llvm-ar;llvm-ranlib;llvm-lib;llvm-strip;llvm-nm;llvm-objcopy;llvm-config;llvm-headers" \
  -DCLANG_DEFAULT_TARGET_TRIPLE=x86_64-linux-musl -DCLANG_DEFAULT_LINKER=lld

%install
for tgt in install-clang install-clang-resource-headers install-lld \
           install-llvm-ar install-llvm-ranlib install-llvm-lib install-llvm-strip \
           install-llvm-nm install-llvm-objcopy install-llvm-config install-llvm-headers; do
  DESTDIR=%{buildroot} cmake --build build %{?_smp_mflags} --target "$tgt"
done
# Unversioned driver links (the install targets normally create these).
[ -e %{buildroot}/usr/bin/clang ] || ln -sf clang-23 %{buildroot}/usr/bin/clang
[ -e %{buildroot}/usr/bin/clang++ ] || ln -sf clang %{buildroot}/usr/bin/clang++
[ -e %{buildroot}/usr/bin/clang-cl ] || ln -sf clang %{buildroot}/usr/bin/clang-cl
[ -e %{buildroot}/usr/bin/clang-cpp ] || ln -sf clang %{buildroot}/usr/bin/clang-cpp
for l in lld-link ld64.lld wasm-ld; do
  [ -e %{buildroot}/usr/bin/$l ] || ln -sf lld %{buildroot}/usr/bin/$l
done
for l in llvm-lib llvm-ranlib; do
  [ -e %{buildroot}/usr/bin/$l ] || ln -sf llvm-ar %{buildroot}/usr/bin/$l
done
[ -e %{buildroot}/usr/bin/llvm-strip ] || ln -sf llvm-objcopy %{buildroot}/usr/bin/llvm-strip
# Binutils-name short links used by build systems.
ln -sf llvm-ar %{buildroot}/usr/bin/ar
ln -sf llvm-ranlib %{buildroot}/usr/bin/ranlib
ln -sf ld.lld %{buildroot}/usr/bin/ld
ln -sf llvm-strip %{buildroot}/usr/bin/strip
ln -sf llvm-nm %{buildroot}/usr/bin/nm
ln -sf llvm-objcopy %{buildroot}/usr/bin/objcopy

%files
/usr/bin/ar
/usr/bin/clang
/usr/bin/clang++
/usr/bin/clang-23
/usr/bin/clang-cl
/usr/bin/clang-cpp
/usr/bin/ld
/usr/bin/ld.lld
/usr/bin/ld64.lld
/usr/bin/lld
/usr/bin/lld-link
/usr/bin/llvm-ar
/usr/bin/llvm-config
/usr/bin/llvm-lib
/usr/bin/llvm-nm
/usr/bin/llvm-objcopy
/usr/bin/llvm-ranlib
/usr/bin/llvm-strip
/usr/bin/nm
/usr/bin/objcopy
/usr/bin/ranlib
/usr/bin/strip
/usr/bin/wasm-ld
/usr/include/llvm
/usr/include/llvm-c
/usr/lib/clang/23/include

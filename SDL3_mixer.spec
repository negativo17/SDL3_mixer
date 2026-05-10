# Tests require network audio device to be working and a valid SDL video device
# to show the mixer:
%bcond tests 0

Name:           SDL3_mixer
Version:        3.2.0
Release:        1%{?dist}
Summary:        An audio mixer that supports various file formats for SDL
License:        Zlib AND MIT AND LicenseRef-Fedora-Public-Domain
# Exceptions on source for installed binaries:
# ./examples: Public domain
# SDL3_mixer-3.2.0/src/dr_libs/LICENSE: MIT No Attribution and/or The Unlicense
# SDL3_mixer-3.2.0/src/dr_libs/dr_flac.h: MIT No Attribution and/or The Unlicense
# SDL3_mixer-3.2.0/src/dr_libs/dr_mp3.h: MIT No Attribution and/or The Unlicense
# SDL3_mixer-3.2.0/src/stb_vorbis/stb_vorbis.h: MIT License and/or The Unlicense
URL:            https://github.com/libsdl-org/SDL_mixer

Source0:        %{url}/releases/download/release-%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  cmake(flac)
BuildRequires:  cmake(ogg)
BuildRequires:  cmake(sdl3) >= 3.2.4
BuildRequires:  cmake(wavpack)
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  pkgconfig(fluidsynth)
BuildRequires:  pkgconfig(libgme)
BuildRequires:  pkgconfig(libmpg123)
BuildRequires:  pkgconfig(libxmp)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(opusfile)
BuildRequires:  pkgconfig(vorbisfile)
BuildRequires:  SDL3-test

%description
This is an audio management library. It provides decoding of many popular audio
file formats, mixing, various DSP processing effects and positional audio.

Audio data can be preloaded, or streamed on-the-fly into the mixer.

SDL3_mixer supports multiple audio devices, and can even mix to a memory buffer
instead of feeding audio hardware in real time.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       cmake-filesystem

%description devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%package tests
Summary:        Tests for the %{name} package
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description tests
The %{name}-tests package contains tests and examples that can be used to verify
the functionality of the installed %{name} package.

%prep
%autosetup -p1

%build
%cmake \
  -DSDLMIXER_AIFF=ON \
  -DSDLMIXER_AU=ON \
  -DSDLMIXER_DEPS_SHARED=ON \
  -DSDLMIXER_EXAMPLES=ON \
  -DSDLMIXER_EXAMPLES_INSTALL=ON \
  -DSDLMIXER_FLAC=ON \
  -DSDLMIXER_FLAC_DRFLAC=ON \
  -DSDLMIXER_FLAC_LIBFLAC=ON \
  -DSDLMIXER_FLAC_LIBFLAC_SHARED=ON \
  -DSDLMIXER_GME=ON \
  -DSDLMIXER_GME_SHARED=ON \
  -DSDLMIXER_INSTALL=ON \
  -DSDLMIXER_INSTALL_CPACK=ON \
  -DSDLMIXER_INSTALL_MAN=ON \
  -DSDLMIXER_MIDI=ON \
  -DSDLMIXER_MIDI_FLUIDSYNTH=ON \
  -DSDLMIXER_MIDI_FLUIDSYNTH_SHARED=ON \
  -DSDLMIXER_MIDI_TIMIDITY=ON \
  -DSDLMIXER_MOD=ON \
  -DSDLMIXER_MOD_XMP=ON \
  -DSDLMIXER_MOD_XMP_LITE=OFF \
  -DSDLMIXER_MOD_XMP_SHARED=ON \
  -DSDLMIXER_MP3=ON \
  -DSDLMIXER_MP3_DRMP3=ON \
  -DSDLMIXER_MP3_MPG123=ON \
  -DSDLMIXER_MP3_MPG123_SHARED=ON \
  -DSDLMIXER_OPUS=ON \
  -DSDLMIXER_OPUS_SHARED=ON \
  -DSDLMIXER_RELOCATABLE=OFF \
  -DSDLMIXER_STRICT=OFF \
  -DSDLMIXER_TESTS=ON \
  -DSDLMIXER_TESTS_INSTALL=ON \
  -DSDLMIXER_VENDORED=OFF \
  -DSDLMIXER_VOC=ON \
  -DSDLMIXER_VORBIS_STB=ON \
  -DSDLMIXER_VORBIS_TREMOR=OFF \
  -DSDLMIXER_VORBIS_VORBISFILE=ON \
  -DSDLMIXER_VORBIS_VORBISFILE_SHARED=ON \
  -DSDLMIXER_WAVE=ON \
  -DSDLMIXER_WAVPACK=ON \
  -DSDLMIXER_WAVPACK_DSD=ON \
  -DSDLMIXER_WAVPACK_SHARED=ON \
  -DSDLMIXER_WERROR=OFF

%cmake_build

%install
%cmake_install

%if %{with tests}
%check
cd %{_vpath_builddir}
test/testaudiodecoder examples/sword.wav
test/testmixer examples/sword.wav examples.music.mp3
test/testspatialization examples/sword.wav examples.music.mp3
%endif

%files
%license LICENSE.txt
%doc CHANGES.txt README.md
%{_libdir}/lib%{name}.so.0
%{_libdir}/lib%{name}.so.0.*

%files devel
%{_libdir}/lib%{name}.so
%{_includedir}/%{name}/
%{_libdir}/cmake/%{name}/
%{_libdir}/pkgconfig/sdl3-mixer.pc
%{_mandir}/man3/MIX_*.3*
%{_mandir}/man3/SDL_MIXER_*.3*

%files tests
%{_libexecdir}/installed-tests/%{name}
%{_libexecdir}/installed-examples/%{name}

%changelog
* Sun May 10 2026 Simone Caronni <negativo17@gmail.com> - 3.2.0-1
- First build.

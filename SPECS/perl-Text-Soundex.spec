Name:           perl-Text-Soundex
Version:        3.05
Release:        1%{?dist}
Summary:        Implementation of the soundex algorithm
Summary(ru):    Реализация алгоритма Soundex
# RU: Изначально лицензия была "copyright only"; начиная с 3.05 добавлена Perl-лицензия,
# RU: при этом исходный текст лицензии сохранён.
# EN: The original license was "copyright only"; since 3.05 a Perl license was added,
# EN: while keeping the original license text.
License:        Soundex AND (GPL-1.0-or-later OR Artistic-1.0-Perl)
URL:            https://metacpan.org/release/Text-Soundex
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Text-Soundex-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: XS-модуль (архитектурный пакет), поэтому BuildArch не задаём как noarch.
# EN: XS module (arch-dependent), so do not force BuildArch to noarch.

# RU: Сборочные зависимости.
# EN: Build dependencies.
BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(strict)

# RU: Runtime (и достаточно для сборки).
# EN: Runtime deps (also sufficient for build).
BuildRequires:  perl(deprecate)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(if)
BuildRequires:  perl(XSLoader)

# RU: Тесты.
# EN: Tests.
BuildRequires:  perl(Test::More)

Requires:       perl(Carp)
Requires:       perl(deprecate)
Requires:       perl(Text::Unidecode)
Requires:       perl(XSLoader)

# RU: Избегаем мусорных provides/requires (в т.ч. от документации), если макрос доступен.
# EN: Avoid noisy provides/requires (incl. doc-related), if the macro is available.
%{?perl_default_filter}

%description
Soundex is a phonetic algorithm for indexing names by sound, as pronounced in
English. This module implements the original soundex algorithm developed by
Robert Russell and Margaret Odell, as well as a variation called "American
Soundex".

%description -l ru
Soundex — фонетический алгоритм индексирования имён “по звучанию” (в английском
произношении). Модуль реализует оригинальный Soundex (Роберт Расселл и Маргарет
Оделл) и вариант “American Soundex”.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       perl-Test-Harness

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Тесты из %{name}-%{version}. Запуск: "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n Text-Soundex-%{version}

# RU: Помогаем генераторам распознать Perl-скрипты в тестах.
# EN: Help generators recognize Perl scripts in the testsuite.
for F in t/*.t; do
    perl -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!\s*perl}{$Config{startperl}}' "$F"
    chmod +x "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1 \
    OPTIMIZE="%{optflags}"

%make_build

%install
%make_install
%perl_process_packlist
%perl_gen_filelist

# RU: Устанавливаем тесты (подпакет tests).
# EN: Install tests (tests subpackage).
mkdir -p %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}

cat > %{buildroot}%{_libexecdir}/%{name}/test << 'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} && exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

# RU: Чистим пустые .bs, если вдруг образовались.
# EN: Remove empty .bs files if they were generated.
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%{_fixperms} -c %{buildroot}

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%license LICENSE
%doc Changes README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 3.05-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

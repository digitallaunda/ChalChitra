#!/usr/bin/perl
# scrub.pl <redact.tsv> <own-prefix,...> <file>...
# Rewrites names in text files per the redact list, then prints any file whose path
# or text still matches. Exit 1 if anything is left. Binary files are only path-checked.
use strict; use warnings;
my ($list, $own, @files) = @ARGV;
my @own = split /,/, $own;
my @rules;
open my $fh, '<', $list or die "$list: $!";
while (<$fh>) {
  chomp; next if /^#/ || !/\S/;
  my ($re, $rep, $scope) = split /\t/;
  push @rules, [qr/$re/i, $rep, ($scope // 'all')];
}
my $left = 0;
for my $f (@files) {
  my $mine = grep { $f =~ m{^(\./)?\Q$_\E(/|$)} } @own;
  my @r = grep { $_->[2] eq 'all' || $mine } @rules;
  for (@r) { if ($f =~ $_->[0]) { print "path: $f\n"; $left = 1; last } }
  next if -B $f;
  open my $in, '<:raw', $f or next; local $/; my $t = <$in>; close $in;
  my $o = $t;
  $t =~ s/$_->[0]/$_->[1]/g for @r;
  if ($t ne $o) { open my $out, '>:raw', $f or die "$f: $!"; print $out $t; close $out }
  for (@r) { if ($t =~ $_->[0]) { print "text: $f\n"; $left = 1; last } }
}
exit $left;

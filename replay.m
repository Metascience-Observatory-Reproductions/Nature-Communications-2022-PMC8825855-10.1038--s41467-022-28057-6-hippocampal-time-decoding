% Regenerate the last nine rows of the Halves and Odd/Even columns of Supplementary Fig. 7c
% (Nature Communications 2022, DOI 10.1038/s41467-022-28057-6). Runs in MATLAB and GNU Octave.
% MATLAB's default generator (fresh session or rng('default')) is the Mersenne Twister seeded with 5489;
% Octave loads the same state from mt19937_seed5489_state.txt.
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(148, 1);

fid = fopen('Suppl_Fig_7c_Reconstructed_time_accuracy.csv'); fgetl(fid); T = [];
while true
  l = fgetl(fid); if ~ischar(l), break; end
  f = strsplit(l, ',', 'CollapseDelimiters', false);
  v = nan(1, 5);
  for j = 1:5, if ~isempty(f{j}), v(j) = str2double(f{j}); end, end
  T(end+1, :) = v;   %#ok<AGROW>  columns: sheet_row, Halves, Quarters, Odd/Even, Leave-one-out
end
fclose(fid);

tol = 1e-12; ok = 0; n = 0;
cols = [2 4];  pos = [139 130];  b = [0.08289525208989175 0.0535659413034479];  names = {'Halves', 'Odd/Even'};
for k = 1:2
  lo = min(T(T(:,1) >= 3 & T(:,1) <= 47, cols(k)));          % smallest value of rows 3-47
  g = lo + b(k) * u(pos(k)+1 : pos(k)+9);                     % stream positions pos .. pos+8 (0-based)
  p = T(T(:,1) >= 48 & T(:,1) <= 56, cols(k));
  good = abs(p - g) <= tol;
  fprintf('%s: %d of 9 cells reproduced; max |published - generated| = %.2g\n', names{k}, nnz(good), max(abs(p - g)));
  ok = ok + nnz(good); n = n + 9;
end
fprintf('\n%d of %d published cells reproduced in MATLAB/Octave.\n', ok, n);

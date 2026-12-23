<?php
declare(strict_types=1);
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function finish(int $code): void { http_response_code($code); exit; }
if (!function_exists('mail')) finish(503);
if ($_SERVER['REQUEST_METHOD'] === 'GET') finish(204);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') finish(405);
if (($_SERVER['HTTP_ORIGIN'] ?? '') !== 'https://razaspire.com') finish(403);
if (strpos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== 0) finish(415);
$raw = file_get_contents('php://input', false, null, 0, 14001);
if ($raw === false || strlen($raw) > 14000) finish(413);
$d = json_decode($raw, true);
if (!is_array($d) || !empty($d['website'])) finish(400);
foreach (['name','brief','email','service'] as $key) {
    if (!isset($d[$key]) || !is_string($d[$key]) || trim($d[$key]) === '' || strlen($d[$key]) > 8500) finish(400);
}
$email = trim($d['email']);
if (preg_match('/[\r\n<>,;]/', $email) || !filter_var($email,FILTER_VALIDATE_EMAIL)) finish(400);
$waitlist = $d['service'] === 'App waitlist';
if ($waitlist) {
    $allowed = json_decode(file_get_contents(__DIR__.'/waitlists.json'), true);
    if (!is_array($allowed) || !in_array($d['slug'] ?? null, $allowed, true)) finish(400);
}
$lock = fopen(sys_get_temp_dir().'/razaspire-'.hash('sha256',__DIR__.$_SERVER['REMOTE_ADDR']), 'c+');
if (!$lock || !flock($lock, LOCK_EX)) finish(503);
$now = time();
$recent = array_filter(explode(',',stream_get_contents($lock)),static fn($t)=>(int)$t > $now-600);
if (count($recent) >= 6) finish(429);
$recent[]=$now;
rewind($lock);
ftruncate($lock,0);
fwrite($lock,implode(',',$recent));
fclose($lock);
$support = in_array($d['service'], ['App support','Product feedback'],true);
$to = $support ? 'support@razaspire.com' : 'hello@razaspire.com';
$subject = $support ? 'Razaspire app support' : ($d['service']==='Studio updates' ? 'Razaspire newsletter request' : 'Razaspire project inquiry');
if ($waitlist) $subject = 'Razaspire waitlist ['.$d['slug'].']';
$headers = ['From'=>'Razaspire Website <support@razaspire.com>', 'Reply-To'=>$email, 'MIME-Version'=>'1.0', 'Content-Type'=>'text/plain; charset=UTF-8','Content-Transfer-Encoding'=>'base64'];
$msg = implode("\r\n\r\n",['Name: '.$d['name'],'Email: '.$email,'Service: '.$d['service'],$d['brief']]);
finish(mail($to,$subject,chunk_split(base64_encode($msg)),$headers) ? 204 : 502);

def generate_email(company, sector, website, relevance):

    html_email = f"""
<html>
<body style="margin:0;padding:0;background:#f2f5f9;font-family:Segoe UI,Arial">

<table width="100%" cellpadding="0" cellspacing="0">
<tr>
<td align="center" style="padding:30px">

<table width="600" cellpadding="0" cellspacing="0"
style="background:white;border-radius:6px">

<tr>
<td style="background:#0d47a1;color:white;padding:24px 30px">

<div style="font-size:22px;font-weight:600">
MIT-ADT University
</div>

<div style="font-size:12px;color:#c7dcff;margin-top:6px">
    School of Computing · School of Artificial Intelligence
</div>

</td>
</tr>

<tr>
<td style="padding:30px;font-size:15px;line-height:1.7;color:#333">

<p>Dear Sir/Madam,</p>

<p>
Greetings from <b style="color:#0d47a1">MIT-ADT University, Pune</b>.
</p>

<p>
It was a privilege to witness the innovation ecosystem at the
<b>India AI Impact Summit 2026</b>. We are keen to explore
a collaboration with <b>{company}</b> in the <b>{sector}</b> domain.
</p>

<p>
MIT-ADT University is launching the <b>School of AI</b> with
specializations in Artificial Intelligence & Machine Learning
and Data Science, with three major verticals:
<b>Agriculture, Healthcare, and FinTech</b>.
</p>

<table width="100%" cellpadding="0" cellspacing="0"
style="background:#f6f8fb;border-left:4px solid #0d47a1;margin:22px 0">

<tr>
<td style="padding:18px">

<b>Potential Areas of Collaboration</b><br><br>

{relevance}

</td>
</tr>

</table>

<p>
Given your work in this sector, we believe there is strong potential
to collaborate for innovation, research, and talent development.
</p>

<p>
We would be glad to connect with your team for a brief discussion.
</p>

<p style="margin-top:30px">

<b style="color:#0d47a1">Prof. Dr. Ganesh R. Pathak</b><br>
Dean, School of Computing<br>
MIT-ADT University

</p>

</td>
</tr>

</table>

</td>
</tr>
</table>

</body>
</html>
"""

    return html_email
  
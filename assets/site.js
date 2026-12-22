(function(){
  var b=document.querySelector('.navbtn'),n=document.querySelector('.nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false')});}
  var f=document.getElementById('pf');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();
    function v(id){var x=document.getElementById(id);return x?x.value.trim():''}
    var body='Business name: '+v('f1')+'\nWebsite or Google/Facebook link: '+v('f2')+'\nWhat I need: '+v('f4')+'\nMy email: '+v('f3');
    location.href='mailto:amitbakale@gmail.com?subject='+encodeURIComponent('Free preview request: '+v('f1'))+'&body='+encodeURIComponent(body);
  });}
})();

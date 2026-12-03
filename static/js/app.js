const limpiarTexto = (valor) => typeof valor === 'string' && valor.trim().toLowerCase() === 'string' ? '' : (valor ?? '');
function mensajeDeError(error) {
    const detalle = error?.detail ?? error?.datos?.detail ?? error?.message ?? error;
    if (Array.isArray(detalle)) return detalle.map(e => `${e.loc?.slice(1).join('.') || 'Campo'}: ${e.msg}`).join(' · ');
    return typeof detalle === 'string' ? detalle : 'No se pudo completar la solicitud.';
}
function aviso(mensaje, tipo='is-success') {
    const caja=document.getElementById('avisos'); if(!caja) return;
    const item=document.createElement('div'); item.className=`notification ${tipo}`; item.textContent=mensajeDeError(mensaje); caja.append(item);
    setTimeout(()=>item.remove(),4500);
}
async function pedir(url, opciones={}) {
    try { const respuesta=await fetch(url,opciones); let datos=null; if(respuesta.status!==204) { const tipo=respuesta.headers.get('content-type')||''; datos=tipo.includes('json')?await respuesta.json():await respuesta.text(); }
        return {ok:respuesta.ok, datos};
    } catch(error) { return {ok:false, datos:{detail:'No fue posible conectar con el servidor.'}}; }
}
function validarFormulario(formulario) {
    let valido=formulario.checkValidity(); formulario.querySelectorAll('input,textarea,select').forEach(campo=>{
        campo.classList.toggle('is-danger',!campo.validity.valid); let ayuda=campo.closest('.field')?.querySelector('.help.is-danger');
        if(!campo.validity.valid){if(!ayuda){ayuda=document.createElement('p');ayuda.className='help is-danger';campo.closest('.field')?.append(ayuda);}ayuda.textContent=campo.validationMessage;}
        else ayuda?.remove();
    }); if(!valido) formulario.reportValidity(); return valido;
}
async function conectarFormulario(formulario, url=formulario.action, metodo=formulario.dataset.metodo||'POST') {
    formulario.addEventListener('submit',async evento=>{evento.preventDefault();if(formulario.dataset.enviando==='true'||!validarFormulario(formulario))return;
        formulario.dataset.enviando='true';const boton=formulario.querySelector('button[type="submit"],button:not([type])');if(boton)boton.disabled=true;
        const datos=await pedir(url,{method:metodo,body:new FormData(formulario)});
        if(datos.ok){aviso(formulario.dataset.exito||'Cambios guardados.');setTimeout(()=>location.reload(),500);}
        else {formulario.dataset.enviando='false';if(boton)boton.disabled=false;aviso(mensajeDeError(datos.datos),'is-danger');}
    });
}
function confirmar(mensaje='¿Quieres continuar?') { return new Promise(resolve=>{const modal=document.getElementById('modal-confirmar');if(!modal)return resolve(false);
    modal.querySelector('[data-mensaje]').textContent=mensaje;modal.classList.add('is-active');const cerrar=()=>{modal.classList.remove('is-active');resolve(false);};
    modal.querySelectorAll('.cerrar-modal,.modal-background').forEach(b=>b.onclick=cerrar);modal.querySelector('[data-confirmar]').onclick=()=>{modal.classList.remove('is-active');resolve(true);}; }); }
async function editar({titulo='Editar',url,campos}) { const modal=document.getElementById('modal-editar'),form=document.getElementById('form-editar');if(!modal||!form)return;
    modal.querySelector('[data-titulo-editar]').textContent=titulo;form.replaceChildren();
    campos.forEach(c=>{const field=document.createElement('div');field.className='field';const label=document.createElement('label');label.className='label';label.textContent=c.label;const input=document.createElement(c.tipo==='textarea'?'textarea':'input');input.className=c.tipo==='textarea'?'textarea':'input';if(c.tipo!=='textarea')input.type=c.tipo||'text';input.name=c.nombre;input.value=limpiarTexto(c.valor);input.required=!!c.required;field.append(label,input);form.append(field);});
    modal.classList.add('is-active');modal.querySelectorAll('.cerrar-modal,.modal-background').forEach(b=>b.onclick=()=>modal.classList.remove('is-active'));
    form.onsubmit=async e=>{e.preventDefault();if(form.dataset.enviando==='true'||!validarFormulario(form))return;form.dataset.enviando='true';const boton=form.querySelector('button[type="submit"],button:not([type])');if(boton)boton.disabled=true;const datos=Object.fromEntries(new FormData(form));const r=await pedir(url,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(datos)});if(r.ok){aviso('Cambios guardados.');location.reload();}else{form.dataset.enviando='false';if(boton)boton.disabled=false;aviso(mensajeDeError(r.datos),'is-danger');}};
}
async function eliminarRecurso(url,mensaje='¿Eliminar este elemento?') { if(!await confirmar(mensaje))return;const r=await pedir(url,{method:'DELETE'});if(r.ok){aviso('Elemento eliminado.');location.reload();}else aviso(mensajeDeError(r.datos),'is-danger'); }
function filtrarEn(entrada, selector) { const campo=document.querySelector(entrada);if(!campo)return;campo.addEventListener('input',()=>{const q=campo.value.toLocaleLowerCase();document.querySelectorAll(selector).forEach(el=>el.hidden=!el.textContent.toLocaleLowerCase().includes(q));}); }
document.querySelectorAll('form[data-fetch]').forEach(f=>conectarFormulario(f));
document.addEventListener('click',e=>{const ed=e.target.closest('[data-editar]');if(ed)editar(JSON.parse(ed.dataset.editar));
    const filtrar=e.target.closest('[data-filtro]');if(filtrar)filtrarEn(filtrar.dataset.filtro,filtrar.dataset.objetivo);
});

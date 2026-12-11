// Espaço reservado para os comportamentos da galeria.
const grid=document.getElementById("galleryGrid");
if(grid){
  for(let i=1;i<=70;i++){
    const extension=i<=54?"jpg":"png";
    const figure=document.createElement("figure");
    figure.className="gallery-item";
    const image=document.createElement("img");
    image.src=`assets-galeria/${i}.${extension}`;
    image.alt=`Galeria Boutique das Flores — foto ${i}`;
    image.loading="lazy";
    figure.appendChild(image);
    grid.appendChild(figure);
  }
}
